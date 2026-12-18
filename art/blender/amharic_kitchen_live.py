# Emama's live kitchen, Amharic (12/18): igbo_kitchen_live.py on the Amharic kitchen (amharic_scene.py 'kitchen' patches) +
# the pot looks of the Amharic dishes (src/features/live/dishes_am.ts):
#   fryoil   oil / spiced butter heating (as Hausa)    shiro    smooth orange shiro wat
#   misir    red lentils melting in berbere            firfir   injera pieces in red sauce
#   dorowat  dark red doro wat with chicken + eggs     ('red' = berbere in oil, the Igbo stew look)
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/amharic_kitchen_live.py -- <repo>/public/world/amharic/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import amharic_scene
_, KITCHEN_SRC = amharic_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'fryoil': potfill('#d8a43a', [('#f0c860', 6, 0.02)], noise='#cc9630'),                         # oil / kibe heating\n"
     "    'shiro': potfill('#c8742a', [('#d88a3a', 8, 0.03)], noise='#b8682a'),                          # shiro wat\n"
     "    'misir': potfill('#b8321a', [('#d8642a', 18, 0.02), ('#902412', 6, 0.03)], noise='#a42a16'),   # misir wat\n"
     "    'firfir': potfill('#a8381a', [('#cdbb9a', 14, 0.04), ('#8a2c14', 6, 0.03)], noise='#9a3016'),  # firfir\n"
     "    'dorowat': potfill('#6a1a0e', [('#7a3418', 6, 0.06), ('#f4f1ea', 3, 0.045)], noise='#5a140a'),  # doro wat\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'amharic_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
