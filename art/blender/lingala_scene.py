# Lingala / Kinshasa versions of the Igbo lesson scenes (12/14, notes/lingala-plan.md). Each one patches the IGBO scene
# script directly (same layout + camera), so every tap box / walk spot in the JSON stays valid; only the look changes.
#
#   blender -b -P art/blender/lingala_scene.py -- <scene> <the Igbo script's own args ...>
#     room    -> igbo_room.py      : Esengo's room: a pale-blue painted wall, a liputa blanket, a plastic woven mat
#     obi     -> igbo_obi.py       : Koko Ndombe's veranda in the lopango: painted cement wall (cream over sky blue), a
#                                    rusty tin roof, a painted metal door
#     school  -> igbo_school.py    : white classroom with a sky-blue dado (school uniform colours), a navy bag
#     food    -> igbo_foodstall.py : a wax-print table cloth, a blue + red + yellow umbrella
#     kitchen -> igbo_kitchen.py   : Mama's kuku: grey-beige cement walls, a rusty tin roof, pondu in the pot
#     shop    -> igbo_shop.py      : Mama Nsimba's magazini: sky-blue walls, a yellow band, a red counter
#     cloth   -> igbo_clothstall.py: liputa wax prints at the Zando, a striped umbrella
# A patch = (old text, new text); every old text must be found, or the run stops.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

ZINC = "noisy('RustTin', '#8e6a4a', '#6e4e34', scale=40, detail=4, rough=0.8)"
ZINCD = "noisy('RustTinDark', '#5e4632', '#4a3626', scale=40, detail=4, rough=0.8)"
PATCHES = {
    'room': ('igbo_room.py', [
        ("WALL = mat('Wall', '#e9c9a0', rough=0.9)", "WALL = mat('Wall', '#bfdcec', rough=0.9)"),
        ("WALL2 = mat('WallLow', '#b9784e', rough=0.9)", "WALL2 = mat('WallLow', '#2f6fae', rough=0.9)"),
        ("AKWETE = stripes('Akwete', ['#6e1430', '#d9a520', '#1f5f3a', '#d9a520'], scale=7)",
         "AKWETE = stripes('Liputa', ['#1f5fae', '#f2c230', '#d8501e', '#f2c230'], scale=5)"),
        ("RUG = stripes('Rug', ['#b3121f', '#f1d27a', '#2b3a6b', '#f1d27a'], scale=1.2)",
         "RUG = stripes('PlasticMat', ['#2f8a5a', '#f2e8c8', '#c8321e', '#f2e8c8'], scale=2.4)"),
    ]),
    'obi': ('igbo_obi.py', [
        ("MUD = noisy('ObiMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('PaintCream', '#efe4c4', '#e2d6b2', scale=9, detail=3, rough=0.85)"),
        ("MUDL = noisy('ObiMudLight', '#d9a06a', '#cf9560', scale=9, detail=3, rough=0.95)",
         "MUDL = noisy('PaintSky', '#4a9ad0', '#428cc0', scale=9, detail=3, rough=0.7)"),
        ("THATCH = noisy('Thatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)", f"THATCH = {ZINC}"),
        ("THATCHD = noisy('ThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)", f"THATCHD = {ZINCD}"),
        ("    cone((k * 0.62, 2.97, 1.9), 0.12, 0.0, 0.02, ULI, verts=3, rot=(math.radians(90), 0, math.radians(180)), name='UliTri')\n"
         "    cone((k * 0.62 + 0.31, 2.97, 1.62), 0.06, 0.0, 0.02, WHITE, verts=12, rot=(math.radians(90), 0, 0), name='UliDot')",
         "    pass                                                                 # no Igbo uli: a plain painted wall"),
        ("box((0, 2.97, 1.42), (W, 0.02, 0.05), ULI, bevel=0, name='UliLine')",
         "box((0, 2.97, 1.42), (W, 0.03, 0.08), mat('PaintRed', '#c8321e', 0.7), bevel=0, name='PaintBand')"),
        ("box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), DARK, bevel=0, name='Doorway')",
         """box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), mat('MetalDoor', '#2a6a5a', 0.5), bevel=0, name='Doorway')    # a painted metal door
for r in range(4):
    box((DOORX, 2.945, 0.3 + r * 0.45), (0.85, 0.02, 0.04), mat('DoorRib', '#1f5a4a', 0.5), bevel=0, name='DoorRib')"""),
    ]),
    'school': ('igbo_school.py', [
        ("WALL = noisy('Plaster', '#efe3c6', '#e4d6b4', scale=8, detail=2, rough=0.9)",
         "WALL = noisy('Plaster', '#f2f0e6', '#e6e2d4', scale=8, detail=2, rough=0.9)"),
        ("DADO = mat('Dado', '#3f8a6a', 0.8)", "DADO = mat('Dado', '#3a8ac8', 0.8)"),
        ("BAGM = mat('Bag', '#c0272d', 0.75)", "BAGM = mat('Bag', '#1f2f5a', 0.75)"),
        ("BAG2 = mat('BagFlap', '#8e1c22', 0.75)", "BAG2 = mat('BagFlap', '#141f40', 0.75)"),
    ]),
    'food': ('igbo_foodstall.py', [
        ("CLOTH = stripes('TableCloth', ['#1f5f99', '#e3b54a', '#c0392b', '#e3b54a'], scale=1.1)",
         "CLOTH = noisy('WaxCloth', '#1f5fae', '#f2c230', scale=30, detail=2, rough=0.8)"),
        ("UMB = stripes('Umbrella', ['#d62b2b', '#f4c430', '#2e8b57', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#3a8ac8', '#f4c430', '#c8321e', '#f4c430'], scale=1.3)"),
    ]),
    'kitchen': ('igbo_kitchen.py', [
        ("MUD = noisy('KitchenMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('KitchenCement', '#b8ab94', '#a89c86', scale=9, detail=3, rough=0.95)"),
        ("THATCH = noisy('KThatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)", f"THATCH = {ZINC}"),
        ("THATCHD = noisy('KThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)", f"THATCHD = {ZINCD}"),
        ("SOUP = mat('OfeOnugbu', '#3f5a1e', 0.3)", "SOUP = mat('Pondu', '#2c4a1a', 0.3)"),
    ]),
    'shop': ('igbo_shop.py', [
        ("WALL = noisy('ShopWall', '#e9d9a8', '#dccb96', scale=8, detail=3, rough=0.9)",
         "WALL = noisy('ShopWall', '#5aaee0', '#4ea0d2', scale=8, detail=3, rough=0.9)"),
        ("BAND = mat('ShopBand', '#2f7d5a', 0.7)", "BAND = mat('ShopBand', '#f2c230', 0.7)"),
        ("COUNTER = noisy('CounterPaint', '#2f6fae', '#2a64a0', scale=18, rough=0.7)",
         "COUNTER = noisy('CounterPaint', '#c8321e', '#b82a1a', scale=18, rough=0.7)"),
    ]),
    'cloth': ('igbo_clothstall.py', [
        ("WAX1 = noisy('WaxA', '#d8401f', '#f2b020', scale=40, detail=2, rough=0.8)",
         "WAX1 = noisy('LiputaA', '#1f5fae', '#f2c230', scale=40, detail=2, rough=0.8)"),
        ("WAX3 = noisy('WaxC', '#5a2a9a', '#20b0a0', scale=40, detail=2, rough=0.8)",
         "WAX3 = noisy('LiputaC', '#c8321e', '#1d7a4a', scale=40, detail=2, rough=0.8)"),
        ("UMB = stripes('Umbrella', ['#2b6cd6', '#f4f4f0', '#2b6cd6', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#3a8ac8', '#f4c430', '#c8321e', '#f4f4f0'], scale=1.3)"),
    ]),
}


def patched(scene):
    """(path, text) of the Igbo scene script with the Lingala patches for `scene`."""
    script, patches = PATCHES[scene]
    path = os.path.join(HERE, script)
    src = open(path, encoding='utf-8').read()
    for old, new in patches:
        if old not in src:
            raise SystemExit(f'lingala_scene: patch not found in {script}: {old[:70]!r}')
        src = src.replace(old, new)
    return path, src


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:]
    scene, rest = argv[0], argv[1:]
    path, src = patched(scene)
    sys.argv = ['blender', '--'] + rest
    exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
