# Ma's live kitchen, Mooré (12/17): igbo_kitchen_live.py on the Mooré kitchen (moore_scene.py 'kitchen' patches) +
# the pot looks of the Mooré dishes (src/features/live/dishes_mo.ts). The foods are the same as other languages' ones,
# so the looks are copied from those scripts:
#   sagbo    thick white millet / maize tô (Shona 'sadza')         zeedo   baobab-leaf sauce (Hausa 'kuka', miyan kuka)
#   fryoil   oil heating for the samsa (Hausa)                     samsa   bean fritters frying (Hausa 'kosai')
#   benga    beans cooked soft (Lingala 'madesu')
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/moore_kitchen_live.py -- <repo>/public/world/moore/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import moore_scene
_, KITCHEN_SRC = moore_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'sadza': potfill('#f3efe2', [('#fbf9f0', 22, 0.03), ('#e4ddc8', 8, 0.025)], noise='#ebe5d2'), # thick sagbo\n"
     "    'kuka': potfill('#3e4a22', [('#2c3a18', 14, 0.03), ('#4a2e1a', 6, 0.02), ('#8a2a2a', 4, 0.035)], noise='#34401c'),  # zẽedo\n"
     "    'fryoil': potfill('#d8a43a', [('#f0c860', 6, 0.02)], noise='#cc9630'),                         # oil heating\n"
     "    'kosai': potfill('#d39a34', [('#b8661e', 9, 0.05), ('#c97a26', 6, 0.045)]),                    # samsa frying\n"
     "    'madesu': potfill('#7a4a2a', [('#5a2e1c', 22, 0.03), ('#b8462a', 5, 0.03)], noise='#6a3e22'),  # bɛnga\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'moore_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
