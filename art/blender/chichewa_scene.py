# Chichewa / Malawi versions of the Igbo lesson scenes (12/14, notes/chichewa-plan.md). Each one patches the IGBO scene
# script directly (same layout + camera), so every tap box / walk spot in the JSON stays valid; only the look changes.
#
#   blender -b -P art/blender/chichewa_scene.py -- <scene> <the Igbo script's own args ...>
#     room    -> igbo_room.py      : Chikondi's room: pale blue wall over a brown band, a chitenje blanket, a reed mat (mphasa)
#     obi     -> igbo_obi.py       : Agogo Banda's house at the bwalo: burnt-brick red walls, thatch, a dark band
#     school  -> igbo_school.py    : white classroom with a blue dado, a black bag
#     food    -> igbo_foodstall.py : a red + green table cloth, a black / red / green umbrella (the flag colours)
#     kitchen -> igbo_kitchen.py   : Mayi's kitchen: brick-red mud walls, thatch, ndiwo (greens) in the pot
#     shop    -> igbo_shop.py      : Mayi Phiri's sitolo: cream walls, a green band, a red counter
#     cloth   -> igbo_clothstall.py: chitenje wrap cloths at the msika, a striped umbrella
# A patch = (old text, new text); every old text must be found, or the run stops.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = {
    'room': ('igbo_room.py', [
        ("WALL = mat('Wall', '#e9c9a0', rough=0.9)", "WALL = mat('Wall', '#cfe0ea', rough=0.9)"),
        ("WALL2 = mat('WallLow', '#b9784e', rough=0.9)", "WALL2 = mat('WallLow', '#6a4a32', rough=0.6)"),
        ("AKWETE = stripes('Akwete', ['#6e1430', '#d9a520', '#1f5f3a', '#d9a520'], scale=7)",
         "AKWETE = stripes('Blanket', ['#1d8a5a', '#f2c230', '#7a1e3a', '#f2c230'], scale=5)"),
        ("RUG = stripes('Rug', ['#b3121f', '#f1d27a', '#2b3a6b', '#f1d27a'], scale=1.2)",
         "RUG = stripes('Mphasa', ['#c8a868', '#a88848', '#d8bc80', '#a88848'], scale=3.0)"),
    ]),
    'obi': ('igbo_obi.py', [
        ("MUD = noisy('ObiMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('BurntBrick', '#a8583a', '#984e32', scale=9, detail=3, rough=0.95)"),
        ("MUDL = noisy('ObiMudLight', '#d9a06a', '#cf9560', scale=9, detail=3, rough=0.95)",
         "MUDL = noisy('BrickLight', '#c47a54', '#b86e4a', scale=9, detail=3, rough=0.95)"),
        ("    cone((k * 0.62, 2.97, 1.9), 0.12, 0.0, 0.02, ULI, verts=3, rot=(math.radians(90), 0, math.radians(180)), name='UliTri')\n"
         "    cone((k * 0.62 + 0.31, 2.97, 1.62), 0.06, 0.0, 0.02, WHITE, verts=12, rot=(math.radians(90), 0, 0), name='UliDot')",
         "    pass                                                                 # no Igbo uli: plain brick walls"),
        ("box((0, 2.97, 1.42), (W, 0.02, 0.05), ULI, bevel=0, name='UliLine')",
         "box((0, 2.97, 0.35), (W, 0.03, 0.7), mat('DagaDark', '#5a3a26', 0.9), bevel=0, name='DarkBand')"),
    ]),
    'school': ('igbo_school.py', [
        ("WALL = noisy('Plaster', '#efe3c6', '#e4d6b4', scale=8, detail=2, rough=0.9)",
         "WALL = noisy('Plaster', '#f2f0e6', '#e6e2d4', scale=8, detail=2, rough=0.9)"),
        ("DADO = mat('Dado', '#3f8a6a', 0.8)", "DADO = mat('Dado', '#2f5a9a', 0.8)"),
        ("BAGM = mat('Bag', '#c0272d', 0.75)", "BAGM = mat('Bag', '#202020', 0.75)"),
        ("BAG2 = mat('BagFlap', '#8e1c22', 0.75)", "BAG2 = mat('BagFlap', '#c8201e', 0.75)"),
    ]),
    'food': ('igbo_foodstall.py', [
        ("CLOTH = stripes('TableCloth', ['#1f5f99', '#e3b54a', '#c0392b', '#e3b54a'], scale=1.1)",
         "CLOTH = stripes('TableCloth', ['#c8201e', '#f4efe2', '#2a8a3a', '#f4efe2'], scale=1.1)"),
        ("UMB = stripes('Umbrella', ['#d62b2b', '#f4c430', '#2e8b57', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#1a1a1a', '#c8201e', '#2a8a3a', '#c8201e'], scale=1.3)"),
    ]),
    'kitchen': ('igbo_kitchen.py', [
        ("MUD = noisy('KitchenMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('KitchenBrick', '#9a5a3a', '#8a4e32', scale=9, detail=3, rough=0.95)"),
        ("SOUP = mat('OfeOnugbu', '#3f5a1e', 0.3)", "SOUP = mat('Ndiwo', '#3a6a22', 0.3)"),
    ]),
    'shop': ('igbo_shop.py', [
        ("WALL = noisy('ShopWall', '#e9d9a8', '#dccb96', scale=8, detail=3, rough=0.9)",
         "WALL = noisy('ShopWall', '#efe8d2', '#e2dac2', scale=8, detail=3, rough=0.9)"),
        ("BAND = mat('ShopBand', '#2f7d5a', 0.7)", "BAND = mat('ShopBand', '#2a8a3a', 0.7)"),
        ("COUNTER = noisy('CounterPaint', '#2f6fae', '#2a64a0', scale=18, rough=0.7)",
         "COUNTER = noisy('CounterPaint', '#b8261e', '#a8201a', scale=18, rough=0.7)"),
    ]),
    'cloth': ('igbo_clothstall.py', [
        ("WAX1 = noisy('WaxA', '#d8401f', '#f2b020', scale=40, detail=2, rough=0.8)",
         "WAX1 = noisy('ChitenjeA', '#1d8a5a', '#f2c230', scale=40, detail=2, rough=0.8)"),
        ("WAX3 = noisy('WaxC', '#5a2a9a', '#20b0a0', scale=40, detail=2, rough=0.8)",
         "WAX3 = noisy('ChitenjeC', '#7a1e3a', '#f2c230', scale=40, detail=2, rough=0.8)"),
        ("UMB = stripes('Umbrella', ['#2b6cd6', '#f4f4f0', '#2b6cd6', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#2a8a3a', '#f4f4f0', '#c8201e', '#f4f4f0'], scale=1.3)"),
    ]),
}


def patched(scene):
    """(path, text) of the Igbo scene script with the Shona patches for `scene`."""
    script, patches = PATCHES[scene]
    path = os.path.join(HERE, script)
    src = open(path, encoding='utf-8').read()
    for old, new in patches:
        if old not in src:
            raise SystemExit(f'chichewa_scene: patch not found in {script}: {old[:70]!r}')
        src = src.replace(old, new)
    return path, src


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:]
    scene, rest = argv[0], argv[1:]
    path, src = patched(scene)
    sys.argv = ['blender', '--'] + rest
    exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
