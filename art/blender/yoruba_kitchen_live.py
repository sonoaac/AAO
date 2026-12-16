# Màámi's live kitchen (12/11): igbo_kitchen_live.py on the Yoruba kitchen (yoruba_scene.py 'kitchen' patches: laterite
# walls, zinc roof, ẹ̀fọ́ rírò + àmàlà) + the pot looks of the Yoruba dishes (src/features/live/dishes_yo.ts):
#   water    yam boiling in clear water (ìyán)          ewedu   ẹ̀wẹ̀dú: dark green, slimy, ìrú specks
#   efo      ẹ̀fọ́ rírò: red pepper stew + green leaves     beans   ground bean paste (mọ́ín-mọ́ín, before the oil)
#   moin     the paste with palm oil + pepper (orange)  wraps   mọ́ín-mọ́ín wrapped in leaves, steaming
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for both.
#
#   blender -b -P art/blender/yoruba_kitchen_live.py -- <repo>/public/world/yoruba/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import yoruba_scene
_, KITCHEN_SRC = yoruba_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'water': potfill('#c9b48a', [('#e9dcc0', 4, 0.03)]),                                          # ìyán: yam in water\n"
     "    'ewedu': potfill('#2c4a1a', [('#3f6a24', 18, 0.026), ('#4a2e1a', 7, 0.02)], noise='#22401a'),  # ẹ̀wẹ̀dú + ìrú\n"
     "    'efo': potfill('#b8321a', [('#2f6a22', 18, 0.034), ('#8a2a2a', 4, 0.035), ('#4a2e1a', 5, 0.02)]),  # ẹ̀fọ́ rírò\n"
     "    'beans': potfill('#e2cfa6', [('#d8c090', 6, 0.03)], noise='#d6c196'),                         # bean paste\n"
     "    'moin': potfill('#e0863a', [('#c8501c', 6, 0.026)], noise='#d47432'),                          # + oil + pepper\n"
     "    'wraps': potfill('#c9b48a', [('#3f7a2a', 7, 0.075)]),                                          # leaf parcels steaming\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'yoruba_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
