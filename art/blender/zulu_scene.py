# Zulu versions of the Igbo lesson scenes (12/13, notes/zulu-plan.md). Same layout + camera as the Igbo scripts, so
# every tap box / walk spot in the JSON stays valid; only the look changes (swahili_scene.py does the same for Swahili).
#
#   blender -b -P art/blender/zulu_scene.py -- <scene> <the Igbo script's own args ...>
#     room    -> igbo_room.py      : Nomsa's room: a whitewashed wall with an ochre dado, a beadwork-coloured blanket, a grass mat (icansi)
#     obi     -> igbo_obi.py       : Mkhulu's rondavel: ochre-plastered walls, grass thatch, a plain wooden door, a white band
#                                    with a red + black triangle frieze, an icansi grass mat on the chair
#     school  -> igbo_school.py    : cream classroom, green dado, a navy school bag
#     food    -> igbo_foodstall.py : blue isishweshwe table cloth, a yellow + green umbrella
#     kitchen -> igbo_kitchen.py   : Mama's kitchen hut: ochre walls + grass thatch, chakalaka-red stew, uphuthu on the tray
#     shop    -> igbo_shop.py      : Baba Dube's spaza: bright yellow walls, a green band, a blue counter
#     cloth   -> igbo_clothstall.py: market stall with blue, brown and red isishweshwe prints, a red umbrella
# A patch = (old text, new text); every old text must be found, or the run stops.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

GRASS = "noisy('ZuluThatch', '#b8a06a', '#9a844e', scale=60, detail=6, rough=1.0)"
GRASSD = "noisy('ZuluThatchDark', '#84703e', '#725f32', scale=60, detail=6, rough=1.0)"
PATCHES = {
    'room': ('igbo_room.py', [
        ("WALL = mat('Wall', '#e9c9a0', rough=0.9)", "WALL = mat('Wall', '#f0ebe0', rough=0.9)"),
        ("WALL2 = mat('WallLow', '#b9784e', rough=0.9)", "WALL2 = mat('WallLow', '#b8743a', rough=0.9)"),
        ("AKWETE = stripes('Akwete', ['#6e1430', '#d9a520', '#1f5f3a', '#d9a520'], scale=7)",
         "AKWETE = stripes('Blanket', ['#b8222a', '#141414', '#f4f4f0', '#1f3f8a', '#f4f4f0'], scale=8)"),
        ("RUG = stripes('Rug', ['#b3121f', '#f1d27a', '#2b3a6b', '#f1d27a'], scale=1.2)",
         "RUG = stripes('Icansi', ['#cdb27a', '#b8985e', '#cdb27a', '#a8884e'], scale=3.0)"),
    ]),
    'obi': ('igbo_obi.py', [
        ("MUD = noisy('ObiMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('RondavelOchre', '#c98a4e', '#b87a42', scale=9, detail=3, rough=0.95)"),
        ("MUDL = noisy('ObiMudLight', '#d9a06a', '#cf9560', scale=9, detail=3, rough=0.95)",
         "MUDL = noisy('RondavelBase', '#e6d8bc', '#dccca8', scale=9, detail=3, rough=0.95)"),
        ("THATCH = noisy('Thatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)", f"THATCH = {GRASS}"),
        ("THATCHD = noisy('ThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)", f"THATCHD = {GRASSD}"),
        ("    if abs(k * 0.62 - DOORX) < 0.7: continue", "    continue"),
        ("box((0, 2.97, 1.42), (W, 0.02, 0.05), ULI, bevel=0, name='UliLine')",
         "box((0, 2.97, 1.42), (W, 0.03, 0.12), mat('WhiteBand', '#f2eee4', 0.8), bevel=0, name='WhiteBand')"),
        ("for k in range(4):\n    box((CHX - 0.24 + k * 0.16, CHY + 0.235, 1.2), (0.05, 0.01, 0.3), ULI, bevel=0, name='ChairCarve')",
         "box((CHX, CHY, 0.5), (0.62, 0.52, 0.04), stripes('IcansiMat', ['#cdb27a', '#b8985e', '#cdb27a', '#a8884e'], scale=12), name='IcansiMat')"),
        ("box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), DARK, bevel=0, name='Doorway')",
         """box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), WOODD, bevel=0, name='Doorway')    # a plain wooden plank door
for c in (-1, 1):
    box((DOORX + c * 0.5, 2.95, 0.95), (0.08, 0.05, 1.9), WOOD, bevel=0.02, name='DoorFrame')
for r in range(4):
    box((DOORX, 2.94, 0.3 + r * 0.45), (0.9, 0.02, 0.03), WOOD, bevel=0, name='Plank')
TRI_R = mat('FriezeRed', '#b8222a', 0.8); TRI_K = mat('FriezeBlack', '#1a1410', 0.8)
for k in range(14):                                                              # red + black triangle frieze on the band
    box((-W / 2 + 0.3 + k * (W - 0.6) / 13, 2.955, 1.42), (0.1, 0.02, 0.1), TRI_R if k % 2 else TRI_K, rot=(0, 0.785, 0), bevel=0, name='Frieze')"""),
    ]),
    'school': ('igbo_school.py', [
        ("WALL = noisy('Plaster', '#efe3c6', '#e4d6b4', scale=8, detail=2, rough=0.9)",
         "WALL = noisy('Plaster', '#f2ead6', '#e6dcc4', scale=8, detail=2, rough=0.9)"),
        ("DADO = mat('Dado', '#3f8a6a', 0.8)", "DADO = mat('Dado', '#2f7a4a', 0.8)"),
        ("BAGM = mat('Bag', '#c0272d', 0.75)", "BAGM = mat('Bag', '#1f2f5a', 0.75)"),
        ("BAG2 = mat('BagFlap', '#8e1c22', 0.75)", "BAG2 = mat('BagFlap', '#141f40', 0.75)"),
    ]),
    'food': ('igbo_foodstall.py', [
        ("CLOTH = stripes('TableCloth', ['#1f5f99', '#e3b54a', '#c0392b', '#e3b54a'], scale=1.1)",
         "CLOTH = noisy('ShweCloth', '#1f3f8a', '#e8eaf2', scale=60, detail=2, rough=0.8)"),
        ("UMB = stripes('Umbrella', ['#d62b2b', '#f4c430', '#2e8b57', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#f4c430', '#2e8b57', '#f4c430', '#2e8b57'], scale=1.3)"),
    ]),
    'kitchen': ('igbo_kitchen.py', [
        ("MUD = noisy('KitchenMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('KitchenOchre', '#c98a4e', '#b87a42', scale=9, detail=3, rough=0.95)"),
        ("THATCH = noisy('KThatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)", f"THATCH = {GRASS}"),
        ("THATCHD = noisy('KThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)", f"THATCHD = {GRASSD}"),
        ("SOUP = mat('OfeOnugbu', '#3f5a1e', 0.3)", "SOUP = mat('Chakalaka', '#b8482a', 0.3)"),
        ("FUFU = mat('Fufu', '#f2ead6', 0.7)", "FUFU = noisy('Uphuthu', '#f2ead2', '#e2d6b6', scale=80, detail=6, rough=0.9)"),
    ]),
    'shop': ('igbo_shop.py', [
        ("WALL = noisy('ShopWall', '#e9d9a8', '#dccb96', scale=8, detail=3, rough=0.9)",
         "WALL = noisy('ShopWall', '#f2cf3a', '#e6c030', scale=8, detail=3, rough=0.9)"),
        ("BAND = mat('ShopBand', '#2f7d5a', 0.7)", "BAND = mat('ShopBand', '#2e8b57', 0.7)"),
        ("COUNTER = noisy('CounterPaint', '#2f6fae', '#2a64a0', scale=18, rough=0.7)",
         "COUNTER = noisy('CounterPaint', '#2f5fae', '#2a56a0', scale=18, rough=0.7)"),
    ]),
    'cloth': ('igbo_clothstall.py', [
        ("WAX1 = noisy('WaxA', '#d8401f', '#f2b020', scale=40, detail=2, rough=0.8)",
         "WAX1 = noisy('ShweBlue', '#1f3f8a', '#e8eaf2', scale=60, detail=2, rough=0.8)"),
        ("WAX2 = noisy('WaxB', '#1f8a4a', '#f0d040', scale=40, detail=2, rough=0.8)",
         "WAX2 = noisy('ShweBrown', '#6a3a1e', '#e8dcc4', scale=60, detail=2, rough=0.8)"),
        ("WAX3 = noisy('WaxC', '#5a2a9a', '#20b0a0', scale=40, detail=2, rough=0.8)",
         "WAX3 = noisy('ShweRed', '#a81c24', '#f2e2d6', scale=60, detail=2, rough=0.8)"),
        ("UMB = stripes('Umbrella', ['#2b6cd6', '#f4f4f0', '#2b6cd6', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#b8222a', '#f4f4f0', '#b8222a', '#141414'], scale=1.3)"),
    ]),
}


def patched(scene):
    """(path, text) of the Igbo scene script with the Zulu patches for `scene`."""
    script, patches = PATCHES[scene]
    path = os.path.join(HERE, script)
    src = open(path, encoding='utf-8').read()
    for old, new in patches:
        if old not in src:
            raise SystemExit(f'zulu_scene: patch not found in {script}: {old[:70]!r}')
        src = src.replace(old, new)
    return path, src


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:]
    scene, rest = argv[0], argv[1:]
    path, src = patched(scene)
    sys.argv = ['blender', '--'] + rest
    exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
