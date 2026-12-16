# Twi / Asante versions of the Igbo lesson scenes (12/14, notes/twi-plan.md). Same layout + camera as the Igbo scripts,
# so every tap box / walk spot in the JSON stays valid; only the look changes (zulu_scene.py does the same for Zulu).
#
#   blender -b -P art/blender/twi_scene.py -- <scene> <the Igbo script's own args ...>
#     room    -> igbo_room.py      : Ama's room: a pale green wall with a terracotta dado, a kente blanket, a woven mat
#     obi     -> igbo_obi.py       : Nana Owusu's palace veranda: red-polished lower wall, white upper wall, a band of
#                                    adinkra reliefs, dark Asante thatch, a carved door
#     school  -> igbo_school.py    : cream classroom, a brown dado (the Ghana school colours), a maroon bag
#     food    -> igbo_foodstall.py : a wax-print table cloth, a red + yellow + green umbrella
#     kitchen -> igbo_kitchen.py   : Maame's kitchen: ochre-red walls, a rusty zinc-coloured roof, palm-nut soup, fufu on the tray
#     shop    -> igbo_shop.py      : Maame Esi's kiosk: sea-green walls, a yellow band, a red counter
#     cloth   -> igbo_clothstall.py: kente + wax prints at Kejetia, a striped umbrella
# A patch = (old text, new text); every old text must be found, or the run stops.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

GRASS = "noisy('AsanteThatch', '#8a6a3a', '#6e5228', scale=60, detail=6, rough=1.0)"
GRASSD = "noisy('AsanteThatchDark', '#5e4622', '#4c381a', scale=60, detail=6, rough=1.0)"
ZINC = "noisy('RustZinc', '#9a5a32', '#7a4426', scale=40, detail=4, rough=0.8)"
ZINCD = "noisy('RustZincDark', '#6e3e22', '#5a321a', scale=40, detail=4, rough=0.8)"
PATCHES = {
    'room': ('igbo_room.py', [
        ("WALL = mat('Wall', '#e9c9a0', rough=0.9)", "WALL = mat('Wall', '#d6e6c8', rough=0.9)"),
        ("WALL2 = mat('WallLow', '#b9784e', rough=0.9)", "WALL2 = mat('WallLow', '#a8502e', rough=0.9)"),
        ("AKWETE = stripes('Akwete', ['#6e1430', '#d9a520', '#1f5f3a', '#d9a520'], scale=7)",
         "AKWETE = stripes('Kente', ['#e2b21a', '#141414', '#1d7a3a', '#e2b21a', '#c0272d'], scale=9)"),
        ("RUG = stripes('Rug', ['#b3121f', '#f1d27a', '#2b3a6b', '#f1d27a'], scale=1.2)",
         "RUG = stripes('Mat', ['#c8a868', '#8a3a22', '#c8a868', '#1d5a3a'], scale=2.0)"),
    ]),
    'obi': ('igbo_obi.py', [
        ("MUD = noisy('ObiMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('AsanteWhite', '#ece4d2', '#e0d6c0', scale=9, detail=3, rough=0.9)"),
        ("MUDL = noisy('ObiMudLight', '#d9a06a', '#cf9560', scale=9, detail=3, rough=0.95)",
         "MUDL = noisy('AsanteRedPolish', '#9a3a22', '#88321c', scale=9, detail=3, rough=0.5)"),
        ("THATCH = noisy('Thatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)", f"THATCH = {GRASS}"),
        ("THATCHD = noisy('ThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)", f"THATCHD = {GRASSD}"),
        ("box((0, 2.97, 1.42), (W, 0.02, 0.05), ULI, bevel=0, name='UliLine')",
         """box((0, 2.97, 1.42), (W, 0.03, 0.16), mat('ReliefBand', '#e8dcc2', 0.85), bevel=0, name='ReliefBand')
ADK = mat('AdinkraRelief', '#8a3a22', 0.6)
for k in range(12):                                                              # adinkra reliefs: spirals + crosses
    cx = -W / 2 + 0.4 + k * (W - 0.8) / 11
    if k % 2:
        box((cx, 2.95, 1.42), (0.12, 0.02, 0.03), ADK, bevel=0, name='AdinkraBar')
        box((cx, 2.95, 1.42), (0.03, 0.02, 0.12), ADK, bevel=0, name='AdinkraBar')
    else:
        box((cx, 2.95, 1.42), (0.08, 0.02, 0.08), ADK, rot=(0, 0.785, 0), bevel=0, name='AdinkraDiamond')"""),
        ("box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), DARK, bevel=0, name='Doorway')",
         """box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), WOODD, bevel=0, name='Doorway')    # a carved wooden door
for c in (-1, 1):
    box((DOORX + c * 0.5, 2.95, 0.95), (0.08, 0.05, 1.9), WOOD, bevel=0.02, name='DoorFrame')
for r in range(3):
    box((DOORX, 2.945, 0.45 + r * 0.55), (0.6, 0.02, 0.36), WOOD, bevel=0.02, name='DoorPanel')"""),
    ]),
    'school': ('igbo_school.py', [
        ("WALL = noisy('Plaster', '#efe3c6', '#e4d6b4', scale=8, detail=2, rough=0.9)",
         "WALL = noisy('Plaster', '#f0e6cc', '#e4d8ba', scale=8, detail=2, rough=0.9)"),
        ("DADO = mat('Dado', '#3f8a6a', 0.8)", "DADO = mat('Dado', '#7a4a2a', 0.8)"),
        ("BAGM = mat('Bag', '#c0272d', 0.75)", "BAGM = mat('Bag', '#6a1a2a', 0.75)"),
        ("BAG2 = mat('BagFlap', '#8e1c22', 0.75)", "BAG2 = mat('BagFlap', '#4a101c', 0.75)"),
    ]),
    'food': ('igbo_foodstall.py', [
        ("CLOTH = stripes('TableCloth', ['#1f5f99', '#e3b54a', '#c0392b', '#e3b54a'], scale=1.1)",
         "CLOTH = noisy('WaxCloth', '#d8641e', '#2a5a9a', scale=30, detail=2, rough=0.8)"),
        ("UMB = stripes('Umbrella', ['#d62b2b', '#f4c430', '#2e8b57', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#c0272d', '#f4c430', '#1d7a3a', '#f4c430'], scale=1.3)"),
    ]),
    'kitchen': ('igbo_kitchen.py', [
        ("MUD = noisy('KitchenMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('KitchenLaterite', '#b0583a', '#9e4c30', scale=9, detail=3, rough=0.95)"),
        ("THATCH = noisy('KThatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)", f"THATCH = {ZINC}"),
        ("THATCHD = noisy('KThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)", f"THATCHD = {ZINCD}"),
        ("SOUP = mat('OfeOnugbu', '#3f5a1e', 0.3)", "SOUP = mat('Abenkwan', '#a8401e', 0.3)"),
    ]),
    'shop': ('igbo_shop.py', [
        ("WALL = noisy('ShopWall', '#e9d9a8', '#dccb96', scale=8, detail=3, rough=0.9)",
         "WALL = noisy('ShopWall', '#4ab09a', '#40a08a', scale=8, detail=3, rough=0.9)"),
        ("BAND = mat('ShopBand', '#2f7d5a', 0.7)", "BAND = mat('ShopBand', '#f2c230', 0.7)"),
        ("COUNTER = noisy('CounterPaint', '#2f6fae', '#2a64a0', scale=18, rough=0.7)",
         "COUNTER = noisy('CounterPaint', '#b8302a', '#a82a24', scale=18, rough=0.7)"),
    ]),
    'cloth': ('igbo_clothstall.py', [
        ("WAX1 = noisy('WaxA', '#d8401f', '#f2b020', scale=40, detail=2, rough=0.8)",
         "WAX1 = stripes('KenteA', ['#e2b21a', '#141414', '#1d7a3a', '#e2b21a', '#c0272d'], scale=6)"),
        ("WAX3 = noisy('WaxC', '#5a2a9a', '#20b0a0', scale=40, detail=2, rough=0.8)",
         "WAX3 = stripes('KenteB', ['#1f3f8a', '#e2b21a', '#c0272d', '#1f3f8a', '#f2efe6'], scale=6)"),
        ("UMB = stripes('Umbrella', ['#2b6cd6', '#f4f4f0', '#2b6cd6', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#c0272d', '#f4c430', '#1d7a3a', '#141414'], scale=1.3)"),
    ]),
}


def patched(scene):
    """(path, text) of the Igbo scene script with the Twi patches for `scene`."""
    script, patches = PATCHES[scene]
    path = os.path.join(HERE, script)
    src = open(path, encoding='utf-8').read()
    for old, new in patches:
        if old not in src:
            raise SystemExit(f'twi_scene: patch not found in {script}: {old[:70]!r}')
        src = src.replace(old, new)
    return path, src


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:]
    scene, rest = argv[0], argv[1:]
    path, src = patched(scene)
    sys.argv = ['blender', '--'] + rest
    exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
