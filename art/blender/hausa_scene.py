# Hausa versions of the Igbo lesson scenes (12/11, notes/hausa-plan.md). Same layout + camera as the Igbo scripts, so
# every tap box / walk spot in the JSON stays valid; only the look changes (yoruba_scene.py does the same for Yoruba).
#
#   blender -b -P art/blender/hausa_scene.py -- <scene> <the Igbo script's own args ...>
#     room    -> igbo_room.py      : Amina's room: ochre mud plaster, terracotta dado, green + gold zani on the bed, a red woven mat
#     obi     -> igbo_obi.py       : the front of Gidan Sarki (the Emir's palace): ochre mud walls, a flat mud roof
#                                    instead of thatch, a carved wooden door, a dark relief band, a leather cushion
#     school  -> igbo_school.py    : white-washed classroom, green dado, brown school bag
#     food    -> igbo_foodstall.py : indigo + white table cloth, green + white umbrella
#     kitchen -> igbo_kitchen.py   : Inna's kitchen: mud walls + flat mud roof, miyan kuka in the pot, tuwo on the tray
#     shop    -> igbo_shop.py      : Mai Shago's shop: pale green walls, red band, blue counter
#     cloth   -> igbo_clothstall.py: Kasuwa cloth stall: Kano indigo (Kofar Mata dye) cloths, a woven stripe, yellow umbrella
# A patch = (old text, new text); every old text must be found, or the run stops.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

MUDROOF = "noisy('MudRoof', '#b98048', '#a8703a', scale=9, detail=3, rough=0.97)"
PATCHES = {
    'room': ('igbo_room.py', [
        ("WALL = mat('Wall', '#e9c9a0', rough=0.9)", "WALL = mat('Wall', '#e2c08a', rough=0.9)"),
        ("WALL2 = mat('WallLow', '#b9784e', rough=0.9)", "WALL2 = mat('WallLow', '#a4552e', rough=0.9)"),
        ("AKWETE = stripes('Akwete', ['#6e1430', '#d9a520', '#1f5f3a', '#d9a520'], scale=7)",
         "AKWETE = stripes('Zani', ['#1f6b4a', '#e0b030', '#1f6b4a', '#f1e6c8'], scale=8)"),
        ("RUG = stripes('Rug', ['#b3121f', '#f1d27a', '#2b3a6b', '#f1d27a'], scale=1.2)",
         "RUG = stripes('Tabarma', ['#9a2a1e', '#1a1210', '#d8b86a', '#1a1210', '#9a2a1e'], scale=2.6)"),
    ]),
    'obi': ('igbo_obi.py', [
        ("MUD = noisy('ObiMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('PalaceMud', '#c98a4a', '#b87a3e', scale=9, detail=3, rough=0.95)"),
        ("MUDL = noisy('ObiMudLight', '#d9a06a', '#cf9560', scale=9, detail=3, rough=0.95)",
         "MUDL = noisy('PalacePlinth', '#9c5f32', '#8e552c', scale=9, detail=3, rough=0.95)"),
        ("THATCH = noisy('Thatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)", f"THATCH = {MUDROOF}"),
        ("THATCHD = noisy('ThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)",
         "THATCHD = mat('MudRoofEdge', '#8f5f30', 0.95)"),
        ("    if abs(k * 0.62 - DOORX) < 0.7: continue", "    continue"),
        ("box((0, 2.97, 1.42), (W, 0.02, 0.05), ULI, bevel=0, name='UliLine')",
         "box((0, 2.97, 1.42), (W, 0.03, 0.12), mat('ReliefBand', '#8e552c', 0.95), bevel=0.01, name='ReliefBand')"),
        ("for k in range(4):\n    box((CHX - 0.24 + k * 0.16, CHY + 0.235, 1.2), (0.05, 0.01, 0.3), ULI, bevel=0, name='ChairCarve')",
         "box((CHX, CHY, 0.5), (0.62, 0.52, 0.06), stripes('Leather', ['#9a2a1e', '#1f6b4a', '#9a2a1e', '#e0b030'], scale=14), name='LeatherCushion')"),
        ("box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), DARK, bevel=0, name='Doorway')",
         """box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), WOODD, bevel=0, name='Doorway')    # a carved wooden palace door
for r in range(5):
    box((DOORX, 2.94, 0.25 + r * 0.38), (0.86, 0.03, 0.05), WOOD, bevel=0.01, name='DoorRail')
for c in (-1, 1):
    box((DOORX + c * 0.3, 2.94, 0.95), (0.05, 0.03, 1.8), WOOD, bevel=0.01, name='DoorStile')"""),
    ]),
    'school': ('igbo_school.py', [
        ("WALL = noisy('Plaster', '#efe3c6', '#e4d6b4', scale=8, detail=2, rough=0.9)",
         "WALL = noisy('Plaster', '#f2efe6', '#e8e2d4', scale=8, detail=2, rough=0.9)"),
        ("DADO = mat('Dado', '#3f8a6a', 0.8)", "DADO = mat('Dado', '#2f6b4a', 0.8)"),
        ("BAGM = mat('Bag', '#c0272d', 0.75)", "BAGM = mat('Bag', '#7a4a26', 0.75)"),
        ("BAG2 = mat('BagFlap', '#8e1c22', 0.75)", "BAG2 = mat('BagFlap', '#5a361c', 0.75)"),
    ]),
    'food': ('igbo_foodstall.py', [
        ("CLOTH = stripes('TableCloth', ['#1f5f99', '#e3b54a', '#c0392b', '#e3b54a'], scale=1.1)",
         "CLOTH = stripes('TableCloth', ['#1d2f6b', '#f2efe6', '#1d2f6b', '#2c4590'], scale=2.0)"),
        ("UMB = stripes('Umbrella', ['#d62b2b', '#f4c430', '#2e8b57', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#2e8b57', '#f2f2ee', '#2e8b57', '#f2f2ee'], scale=1.3)"),
    ]),
    'kitchen': ('igbo_kitchen.py', [
        ("MUD = noisy('KitchenMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('KitchenMud', '#c98a4a', '#b87a3e', scale=9, detail=3, rough=0.95)"),
        ("THATCH = noisy('KThatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)", f"THATCH = {MUDROOF}"),
        ("THATCHD = noisy('KThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)",
         "THATCHD = mat('KMudRoofEdge', '#8f5f30', 0.95)"),
        ("SOUP = mat('OfeOnugbu', '#3f5a1e', 0.3)", "SOUP = mat('MiyanKuka', '#3a4a22', 0.3)"),
        ("FUFU = mat('Fufu', '#f2ead6', 0.7)", "FUFU = mat('Tuwo', '#f4efe2', 0.7)"),
    ]),
    'shop': ('igbo_shop.py', [
        ("WALL = noisy('ShopWall', '#e9d9a8', '#dccb96', scale=8, detail=3, rough=0.9)",
         "WALL = noisy('ShopWall', '#d6e6c8', '#c8dab8', scale=8, detail=3, rough=0.9)"),
        ("BAND = mat('ShopBand', '#2f7d5a', 0.7)", "BAND = mat('ShopBand', '#9a2a1e', 0.7)"),
        ("COUNTER = noisy('CounterPaint', '#2f6fae', '#2a64a0', scale=18, rough=0.7)",
         "COUNTER = noisy('CounterPaint', '#2c4590', '#273e82', scale=18, rough=0.7)"),
    ]),
    'cloth': ('igbo_clothstall.py', [
        ("WAX1 = noisy('WaxA', '#d8401f', '#f2b020', scale=40, detail=2, rough=0.8)",
         "WAX1 = noisy('KanoIndigo', '#1a2350', '#3a4a8a', scale=40, detail=2, rough=0.8)"),
        ("WAX2 = noisy('WaxB', '#1f8a4a', '#f0d040', scale=40, detail=2, rough=0.8)",
         "WAX2 = stripes('Saki', ['#1a1210', '#f1ebdd', '#1a1210', '#1d2f6b'], scale=30)"),
        ("WAX3 = noisy('WaxC', '#5a2a9a', '#20b0a0', scale=40, detail=2, rough=0.8)",
         "WAX3 = noisy('Shadda', '#d9a520', '#f2e6b0', scale=28, detail=2, rough=0.8)"),
        ("UMB = stripes('Umbrella', ['#2b6cd6', '#f4f4f0', '#2b6cd6', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#f4c430', '#f4f4f0', '#f4c430', '#2e8b57'], scale=1.3)"),
    ]),
}


def patched(scene):
    """(path, text) of the Igbo scene script with the Hausa patches for `scene`."""
    script, patches = PATCHES[scene]
    path = os.path.join(HERE, script)
    src = open(path, encoding='utf-8').read()
    for old, new in patches:
        if old not in src:
            raise SystemExit(f'hausa_scene: patch not found in {script}: {old[:70]!r}')
        src = src.replace(old, new)
    return path, src


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:]
    scene, rest = argv[0], argv[1:]
    path, src = patched(scene)
    sys.argv = ['blender', '--'] + rest
    exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
