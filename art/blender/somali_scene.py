# Somali versions of the Igbo lesson scenes (12/16, notes/somali-plan.md). Each one patches the IGBO scene
# script directly (same layout + camera), so every tap box / walk spot in the JSON stays valid; only the look changes.
#
#   blender -b -P art/blender/somali_scene.py -- <scene> <the Igbo script's own args ...>
#     room    -> igbo_room.py      : Hodan's room: a white-washed wall over a light-blue band, a bright blanket, a woven derin mat
#     obi     -> igbo_obi.py       : Awoowe Nuur's house front: white-washed coral-stone walls, a light-blue plinth
#     school  -> igbo_school.py    : a white classroom with a light-blue dado, a blue bag
#     food    -> igbo_foodstall.py : a light-blue / white table cloth + umbrella (the flag colours)
#     kitchen -> igbo_kitchen.py   : Hooyo's kitchen: white-washed walls, a red suugo sauce in the pot
#     shop    -> igbo_shop.py      : Eedo Sahra's dukaan: white walls, a light-blue band, a teal counter
#     cloth   -> igbo_clothstall.py: bright guntiino + macawis cloth at the big market, a blue-and-white umbrella
# A patch = (old text, new text); every old text must be found, or the run stops.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = {
    'room': ('igbo_room.py', [
        ("WALL = mat('Wall', '#e9c9a0', rough=0.9)", "WALL = mat('Wall', '#f2eee4', rough=0.9)"),
        ("WALL2 = mat('WallLow', '#b9784e', rough=0.9)", "WALL2 = mat('WallLow', '#5aa0d8', rough=0.6)"),
        ("AKWETE = stripes('Akwete', ['#6e1430', '#d9a520', '#1f5f3a', '#d9a520'], scale=7)",
         "AKWETE = stripes('Blanket', ['#c8282a', '#f2a81e', '#1f8a8a', '#f2a81e'], scale=5)"),
        ("RUG = stripes('Rug', ['#b3121f', '#f1d27a', '#2b3a6b', '#f1d27a'], scale=1.2)",
         "RUG = stripes('Derin', ['#d8b878', '#a8803a', '#2a6a9a', '#a8803a'], scale=3.0)"),
    ]),
    'obi': ('igbo_obi.py', [
        ("MUD = noisy('ObiMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('WhiteWash', '#efe8da', '#e4dccc', scale=9, detail=3, rough=0.95)"),
        ("MUDL = noisy('ObiMudLight', '#d9a06a', '#cf9560', scale=9, detail=3, rough=0.95)",
         "MUDL = noisy('CoralStone', '#f6f2e8', '#ece6d8', scale=9, detail=3, rough=0.95)"),
        ("    cone((k * 0.62, 2.97, 1.9), 0.12, 0.0, 0.02, ULI, verts=3, rot=(math.radians(90), 0, math.radians(180)), name='UliTri')\n"
         "    cone((k * 0.62 + 0.31, 2.97, 1.62), 0.06, 0.0, 0.02, WHITE, verts=12, rot=(math.radians(90), 0, 0), name='UliDot')",
         "    pass                                                                 # no Igbo uli: plain white-washed walls"),
        ("box((0, 2.97, 1.42), (W, 0.02, 0.05), ULI, bevel=0, name='UliLine')",
         "box((0, 2.97, 0.35), (W, 0.03, 0.7), mat('Plinth', '#5aa0d8', 0.8), bevel=0, name='DarkBand')"),
    ]),
    'school': ('igbo_school.py', [
        ("WALL = noisy('Plaster', '#efe3c6', '#e4d6b4', scale=8, detail=2, rough=0.9)",
         "WALL = noisy('Plaster', '#f4f2ea', '#e8e4d8', scale=8, detail=2, rough=0.9)"),
        ("DADO = mat('Dado', '#3f8a6a', 0.8)", "DADO = mat('Dado', '#5aa0d8', 0.8)"),
        ("BAGM = mat('Bag', '#c0272d', 0.75)", "BAGM = mat('Bag', '#2a5aa8', 0.75)"),
        ("BAG2 = mat('BagFlap', '#8e1c22', 0.75)", "BAG2 = mat('BagFlap', '#f2f2ec', 0.75)"),
    ]),
    'food': ('igbo_foodstall.py', [
        ("CLOTH = stripes('TableCloth', ['#1f5f99', '#e3b54a', '#c0392b', '#e3b54a'], scale=1.1)",
         "CLOTH = stripes('TableCloth', ['#4a9ad8', '#f4f4f0', '#4a9ad8', '#f4f4f0'], scale=1.1)"),
        ("UMB = stripes('Umbrella', ['#d62b2b', '#f4c430', '#2e8b57', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#4a9ad8', '#f4f4f0', '#4a9ad8', '#f4f4f0'], scale=1.3)"),
    ]),
    'kitchen': ('igbo_kitchen.py', [
        ("MUD = noisy('KitchenMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('KitchenWash', '#e8dcc4', '#dccfb4', scale=9, detail=3, rough=0.95)"),
        ("SOUP = mat('OfeOnugbu', '#3f5a1e', 0.3)", "SOUP = mat('Suugo', '#b8401e', 0.3)"),
    ]),
    'shop': ('igbo_shop.py', [
        ("WALL = noisy('ShopWall', '#e9d9a8', '#dccb96', scale=8, detail=3, rough=0.9)",
         "WALL = noisy('ShopWall', '#f4f0e6', '#e8e2d4', scale=8, detail=3, rough=0.9)"),
        ("BAND = mat('ShopBand', '#2f7d5a', 0.7)", "BAND = mat('ShopBand', '#4a9ad8', 0.7)"),
        ("COUNTER = noisy('CounterPaint', '#2f6fae', '#2a64a0', scale=18, rough=0.7)",
         "COUNTER = noisy('CounterPaint', '#1f8a8a', '#1a7e7e', scale=18, rough=0.7)"),
    ]),
    'cloth': ('igbo_clothstall.py', [
        ("WAX1 = noisy('WaxA', '#d8401f', '#f2b020', scale=40, detail=2, rough=0.8)",
         "WAX1 = noisy('WaxA', '#c8282a', '#f2a81e', scale=40, detail=2, rough=0.8)"),
        ("WAX3 = noisy('WaxC', '#5a2a9a', '#20b0a0', scale=40, detail=2, rough=0.8)",
         "WAX3 = noisy('WaxC', '#1f8a8a', '#e8762a', scale=40, detail=2, rough=0.8)"),
        ("UMB = stripes('Umbrella', ['#2b6cd6', '#f4f4f0', '#2b6cd6', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#4a9ad8', '#f4f4f0', '#4a9ad8', '#f4f4f0'], scale=1.3)"),
    ]),
}


def patched(scene):
    """(path, text) of the Igbo scene script with the Somali patches for `scene`."""
    script, patches = PATCHES[scene]
    path = os.path.join(HERE, script)
    src = open(path, encoding='utf-8').read()
    for old, new in patches:
        if old not in src:
            raise SystemExit(f'somali_scene: patch not found in {script}: {old[:70]!r}')
        src = src.replace(old, new)
    return path, src


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:]
    scene, rest = argv[0], argv[1:]
    path, src = patched(scene)
    sys.argv = ['blender', '--'] + rest
    exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
