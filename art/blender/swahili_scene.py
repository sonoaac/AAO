# Swahili versions of the Igbo lesson scenes (12/13, notes/swahili-plan.md). Same layout + camera as the Igbo scripts, so
# every tap box / walk spot in the JSON stays valid; only the look changes (hausa_scene.py does the same for Hausa).
#
#   blender -b -P art/blender/swahili_scene.py -- <scene> <the Igbo script's own args ...>
#     room    -> igbo_room.py      : Zawadi's room: white lime walls, a blue dado, a red + yellow kanga on the bed, a mkeka mat
#     obi     -> igbo_obi.py       : Mzee Bakari's house: white coral-lime walls, makuti palm thatch, a carved Swahili door
#                                    with brass studs, a carved chair with a kikoi cushion
#     school  -> igbo_school.py    : white classroom, blue dado, green school bag
#     food    -> igbo_foodstall.py : kikoi-striped table cloth, blue + white umbrella
#     kitchen -> igbo_kitchen.py   : Mama's kitchen: white walls + makuti roof, coconut curry in the pot, wali on the tray
#     shop    -> igbo_shop.py      : Mama Rehema's duka: turquoise walls, white band, red counter
#     cloth   -> igbo_clothstall.py: Sokoni kanga stall: red + yellow kanga, a kikoi stripe, a purple kanga, green umbrella
# A patch = (old text, new text); every old text must be found, or the run stops.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

MAKUTI = "noisy('Makuti', '#a8885a', '#8f7246', scale=60, detail=6, rough=1.0)"
PATCHES = {
    'room': ('igbo_room.py', [
        ("WALL = mat('Wall', '#e9c9a0', rough=0.9)", "WALL = mat('Wall', '#f4f1e8', rough=0.9)"),
        ("WALL2 = mat('WallLow', '#b9784e', rough=0.9)", "WALL2 = mat('WallLow', '#3f7aa8', rough=0.9)"),
        ("AKWETE = stripes('Akwete', ['#6e1430', '#d9a520', '#1f5f3a', '#d9a520'], scale=7)",
         "AKWETE = stripes('Kanga', ['#c0272d', '#f2c230', '#c0272d', '#1a1210'], scale=8)"),
        ("RUG = stripes('Rug', ['#b3121f', '#f1d27a', '#2b3a6b', '#f1d27a'], scale=1.2)",
         "RUG = stripes('Mkeka', ['#c8a868', '#7a1c4a', '#c8a868', '#2f7a4a', '#c8a868'], scale=2.6)"),
    ]),
    'obi': ('igbo_obi.py', [
        ("MUD = noisy('ObiMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('CoralLime', '#f2eee4', '#e4dccb', scale=9, detail=3, rough=0.95)"),
        ("MUDL = noisy('ObiMudLight', '#d9a06a', '#cf9560', scale=9, detail=3, rough=0.95)",
         "MUDL = noisy('BarazaStone', '#d8cfbc', '#cbc0aa', scale=9, detail=3, rough=0.95)"),
        ("THATCH = noisy('Thatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)", f"THATCH = {MAKUTI}"),
        ("THATCHD = noisy('ThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)",
         "THATCHD = noisy('MakutiDark', '#7a6038', '#6a522e', scale=60, detail=6, rough=1.0)"),
        ("    if abs(k * 0.62 - DOORX) < 0.7: continue", "    continue"),
        ("box((0, 2.97, 1.42), (W, 0.02, 0.05), ULI, bevel=0, name='UliLine')",
         "box((0, 2.97, 1.42), (W, 0.03, 0.06), mat('BlueBand', '#3f7aa8', 0.8), bevel=0, name='BlueBand')"),
        ("for k in range(4):\n    box((CHX - 0.24 + k * 0.16, CHY + 0.235, 1.2), (0.05, 0.01, 0.3), ULI, bevel=0, name='ChairCarve')",
         "box((CHX, CHY, 0.5), (0.62, 0.52, 0.06), stripes('KikoiCushion', ['#1d4a8a', '#f2efe4', '#e8862a', '#f2efe4'], scale=14), name='KikoiCushion')"),
        ("box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), DARK, bevel=0, name='Doorway')",
         """box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), WOODD, bevel=0, name='Doorway')    # a carved Swahili door with brass studs
box((DOORX, 2.95, 1.92), (1.15, 0.06, 0.16), WOOD, bevel=0.02, name='DoorLintel')
for c in (-1, 1):
    box((DOORX + c * 0.52, 2.95, 0.95), (0.1, 0.06, 1.9), WOOD, bevel=0.02, name='DoorFrame')
box((DOORX, 2.94, 0.95), (0.03, 0.03, 1.8), WOOD, bevel=0, name='DoorPost')
STUD = mat('BrassStud', '#c8952a', 0.35)
for r in range(6):
    for c in (-1, 1):
        box((DOORX + c * 0.22, 2.93, 0.25 + r * 0.3), (0.05, 0.03, 0.05), STUD, bevel=0.015, name='Stud')"""),
    ]),
    'school': ('igbo_school.py', [
        ("WALL = noisy('Plaster', '#efe3c6', '#e4d6b4', scale=8, detail=2, rough=0.9)",
         "WALL = noisy('Plaster', '#f4f1e8', '#e8e3d6', scale=8, detail=2, rough=0.9)"),
        ("DADO = mat('Dado', '#3f8a6a', 0.8)", "DADO = mat('Dado', '#3f7aa8', 0.8)"),
        ("BAGM = mat('Bag', '#c0272d', 0.75)", "BAGM = mat('Bag', '#2f7a4a', 0.75)"),
        ("BAG2 = mat('BagFlap', '#8e1c22', 0.75)", "BAG2 = mat('BagFlap', '#1f5a34', 0.75)"),
    ]),
    'food': ('igbo_foodstall.py', [
        ("CLOTH = stripes('TableCloth', ['#1f5f99', '#e3b54a', '#c0392b', '#e3b54a'], scale=1.1)",
         "CLOTH = stripes('TableCloth', ['#1d4a8a', '#f2efe4', '#e8862a', '#f2efe4'], scale=2.0)"),
        ("UMB = stripes('Umbrella', ['#d62b2b', '#f4c430', '#2e8b57', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#2b6cd6', '#f4f4f0', '#2b6cd6', '#f4f4f0'], scale=1.3)"),
    ]),
    'kitchen': ('igbo_kitchen.py', [
        ("MUD = noisy('KitchenMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('KitchenLime', '#efe9dc', '#e0d8c6', scale=9, detail=3, rough=0.95)"),
        ("THATCH = noisy('KThatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)", f"THATCH = {MAKUTI}"),
        ("THATCHD = noisy('KThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)",
         "THATCHD = noisy('KMakutiDark', '#7a6038', '#6a522e', scale=60, detail=6, rough=1.0)"),
        ("SOUP = mat('OfeOnugbu', '#3f5a1e', 0.3)", "SOUP = mat('MchuziNazi', '#d89a4a', 0.3)"),
        ("FUFU = mat('Fufu', '#f2ead6', 0.7)", "FUFU = mat('Wali', '#f6f2e6', 0.7)"),
    ]),
    'shop': ('igbo_shop.py', [
        ("WALL = noisy('ShopWall', '#e9d9a8', '#dccb96', scale=8, detail=3, rough=0.9)",
         "WALL = noisy('ShopWall', '#9ad6cc', '#8ac8be', scale=8, detail=3, rough=0.9)"),
        ("BAND = mat('ShopBand', '#2f7d5a', 0.7)", "BAND = mat('ShopBand', '#f4f1e8', 0.7)"),
        ("COUNTER = noisy('CounterPaint', '#2f6fae', '#2a64a0', scale=18, rough=0.7)",
         "COUNTER = noisy('CounterPaint', '#b8322a', '#a82c24', scale=18, rough=0.7)"),
    ]),
    'cloth': ('igbo_clothstall.py', [
        ("WAX1 = noisy('WaxA', '#d8401f', '#f2b020', scale=40, detail=2, rough=0.8)",
         "WAX1 = noisy('KangaRed', '#c0272d', '#f2c230', scale=40, detail=2, rough=0.8)"),
        ("WAX2 = noisy('WaxB', '#1f8a4a', '#f0d040', scale=40, detail=2, rough=0.8)",
         "WAX2 = stripes('KikoiStall', ['#1d4a8a', '#f2efe4', '#e8862a', '#f2efe4'], scale=30)"),
        ("WAX3 = noisy('WaxC', '#5a2a9a', '#20b0a0', scale=40, detail=2, rough=0.8)",
         "WAX3 = noisy('KangaPurple', '#5a1c6a', '#f2e6b0', scale=28, detail=2, rough=0.8)"),
        ("UMB = stripes('Umbrella', ['#2b6cd6', '#f4f4f0', '#2b6cd6', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#2e8b57', '#f4f4f0', '#2e8b57', '#f4c430'], scale=1.3)"),
    ]),
}


def patched(scene):
    """(path, text) of the Igbo scene script with the Swahili patches for `scene`."""
    script, patches = PATCHES[scene]
    path = os.path.join(HERE, script)
    src = open(path, encoding='utf-8').read()
    for old, new in patches:
        if old not in src:
            raise SystemExit(f'swahili_scene: patch not found in {script}: {old[:70]!r}')
        src = src.replace(old, new)
    return path, src


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:]
    scene, rest = argv[0], argv[1:]
    path, src = patched(scene)
    sys.argv = ['blender', '--'] + rest
    exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
