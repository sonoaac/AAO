# Yoruba versions of the Igbo lesson scenes (12/11, notes/yoruba-plan.md). Same layout + camera as the Igbo script,
# so every tap box / walk spot in the JSON stays valid; only the look changes (materials, decoration, buildings).
#
#   blender -b -P art/blender/yoruba_scene.py -- <scene> <the Igbo script's own args ...>
#     room  -> igbo_room.py  : Bísí's room: pale blue plaster, àdìrẹ indigo cloth on the bed, a woven ẹní mat
#     obi   -> igbo_obi.py   : the Ààfin (palace) veranda: red laterite wall, zinc roof instead of thatch, no uli
#                              painting, carved veranda posts (opó) with figure heads, beaded cushion on the chief's chair
#     school  -> igbo_school.py    : pale yellow classroom, blue dado, green school bag
#     food    -> igbo_foodstall.py : àdìrẹ indigo table cloth, blue + white umbrella
#     kitchen -> igbo_kitchen.py   : Màámi's ilé ìdáná: zinc roof, laterite walls, ẹ̀fọ́ rírò in the pot, àmàlà on the tray
#     shop    -> igbo_shop.py      : Ìyá Ṣọ́ọ̀bù's corner shop: pale blue walls, maroon band, green counter
#     cloth   -> igbo_clothstall.py: Ọjà cloth stall: àdìrẹ indigo + aṣọ òkè woven cloths, red + white umbrella
#
# A patch = (old text, new text); every old text must be found, or the run stops (so a change in the Igbo script
# can't silently drop a Yoruba patch).
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = {
    'room': ('igbo_room.py', [
        ("WALL = mat('Wall', '#e9c9a0', rough=0.9)", "WALL = mat('Wall', '#cfe0dc', rough=0.9)"),
        ("WALL2 = mat('WallLow', '#b9784e', rough=0.9)", "WALL2 = mat('WallLow', '#5f8f8a', rough=0.9)"),
        ("AKWETE = stripes('Akwete', ['#6e1430', '#d9a520', '#1f5f3a', '#d9a520'], scale=7)",
         "AKWETE = stripes('Adire', ['#1d2f6b', '#8fa6d6', '#1d2f6b', '#2c4590', '#8fa6d6'], scale=9)"),
        ("RUG = stripes('Rug', ['#b3121f', '#f1d27a', '#2b3a6b', '#f1d27a'], scale=1.2)",
         "RUG = stripes('Eni', ['#d8b86a', '#b3121f', '#d8b86a', '#1f6b4a', '#d8b86a'], scale=2.4)"),
    ]),
    'obi': ('igbo_obi.py', [
        ("MUD = noisy('ObiMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('PalaceWall', '#b2502c', '#9c4426', scale=9, detail=3, rough=0.95)"),
        ("MUDL = noisy('ObiMudLight', '#d9a06a', '#cf9560', scale=9, detail=3, rough=0.95)",
         "MUDL = noisy('PalacePlinth', '#e6dccb', '#d8ccb6', scale=9, detail=3, rough=0.95)"),
        ("THATCH = noisy('Thatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)",
         "THATCH = stripes('Zinc', ['#b4bbc0', '#80888e', '#b4bbc0', '#9aa2a8'], scale=46)"),
        ("THATCHD = noisy('ThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)",
         "THATCHD = mat('ZincEdge', '#6f777d', 0.4, metal=0.7)"),
        ("    if abs(k * 0.62 - DOORX) < 0.7: continue", "    continue"),
        ("box((0, 2.97, 1.42), (W, 0.02, 0.05), ULI, bevel=0, name='UliLine')",
         "box((0, 2.97, 0.42), (W, 0.02, 0.05), mat('WhiteBand', '#efe7d8', 0.9), bevel=0, name='Band')"),
        ("""for x in (-3.6, 3.6):
    cyl((x, 1.55, 1.15), 0.08, 2.3, WOODD, verts=10, name='Post')""",
         """for x in (-3.05, 3.05):                                                  # carved veranda posts (opó) with stacked figures
    cyl((x, 1.55, 1.15), 0.1, 2.3, WOODD, verts=12, name='Post')
    for z in (0.55, 1.15, 1.75):
        ball((x, 1.47, z + 0.2), (0.09, 0.08, 0.11), WOOD, name='PostHead')
        cyl((x, 1.5, z), 0.13, 0.12, WOOD, verts=12, name='PostRing')"""),
        ("for k in range(4):\n    box((CHX - 0.24 + k * 0.16, CHY + 0.235, 1.2), (0.05, 0.01, 0.3), ULI, bevel=0, name='ChairCarve')",
         "box((CHX, CHY, 0.5), (0.62, 0.52, 0.06), stripes('Beads', ['#c43c28', '#d9a520', '#1d2f6b', '#f1ebdd'], scale=18), name='BeadCushion')"),
        ("box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), DARK, bevel=0, name='Doorway')",
         """box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), WOODD, bevel=0, name='Doorway')    # carved palace door (ìlẹ̀kùn)
for r in range(4):
    for c in (-1, 1):
        box((DOORX + c * 0.21, 2.94, 0.3 + r * 0.45), (0.32, 0.03, 0.34), WOOD, bevel=0.01, name='DoorPanel')
        ball((DOORX + c * 0.21, 2.92, 0.3 + r * 0.45), (0.07, 0.03, 0.09), WOODD, name='DoorFigure')"""),
    ]),
    'school': ('igbo_school.py', [
        ("WALL = noisy('Plaster', '#efe3c6', '#e4d6b4', scale=8, detail=2, rough=0.9)",
         "WALL = noisy('Plaster', '#f1e2a6', '#e6d394', scale=8, detail=2, rough=0.9)"),
        ("DADO = mat('Dado', '#3f8a6a', 0.8)", "DADO = mat('Dado', '#2c5f9e', 0.8)"),
        ("BAGM = mat('Bag', '#c0272d', 0.75)", "BAGM = mat('Bag', '#2f7a4a', 0.75)"),
        ("BAG2 = mat('BagFlap', '#8e1c22', 0.75)", "BAG2 = mat('BagFlap', '#1f5634', 0.75)"),
    ]),
    'food': ('igbo_foodstall.py', [
        ("CLOTH = stripes('TableCloth', ['#1f5f99', '#e3b54a', '#c0392b', '#e3b54a'], scale=1.1)",
         "CLOTH = stripes('Adire', ['#1d2f6b', '#8fa6d6', '#1d2f6b', '#2c4590', '#8fa6d6'], scale=2.2)"),
        ("UMB = stripes('Umbrella', ['#d62b2b', '#f4c430', '#2e8b57', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#2459a8', '#f2f2ee', '#2459a8', '#f2f2ee'], scale=1.3)"),
    ]),
    'kitchen': ('igbo_kitchen.py', [
        ("MUD = noisy('KitchenMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)",
         "MUD = noisy('KitchenMud', '#ad4f2c', '#984427', scale=9, detail=3, rough=0.95)"),
        ("THATCH = noisy('KThatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)",
         "THATCH = stripes('KZinc', ['#b4bbc0', '#80888e', '#b4bbc0', '#9aa2a8'], scale=46)"),
        ("THATCHD = noisy('KThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)",
         "THATCHD = mat('KZincEdge', '#6f777d', 0.4, metal=0.7)"),
        ("SOUP = mat('OfeOnugbu', '#3f5a1e', 0.3)", "SOUP = mat('EfoRiro', '#2f5a1a', 0.3)"),
        ("FUFU = mat('Fufu', '#f2ead6', 0.7)", "FUFU = mat('Amala', '#6e4b34', 0.7)"),
    ]),
    'shop': ('igbo_shop.py', [
        ("WALL = noisy('ShopWall', '#e9d9a8', '#dccb96', scale=8, detail=3, rough=0.9)",
         "WALL = noisy('ShopWall', '#cfe3ea', '#bfd6de', scale=8, detail=3, rough=0.9)"),
        ("BAND = mat('ShopBand', '#2f7d5a', 0.7)", "BAND = mat('ShopBand', '#8a2a3a', 0.7)"),
        ("COUNTER = noisy('CounterPaint', '#2f6fae', '#2a64a0', scale=18, rough=0.7)",
         "COUNTER = noisy('CounterPaint', '#2f7a4a', '#286a40', scale=18, rough=0.7)"),
    ]),
    'cloth': ('igbo_clothstall.py', [
        ("WAX1 = noisy('WaxA', '#d8401f', '#f2b020', scale=40, detail=2, rough=0.8)",
         "WAX1 = noisy('AdireA', '#1d2f6b', '#8fa6d6', scale=40, detail=2, rough=0.8)"),
        ("WAX2 = noisy('WaxB', '#1f8a4a', '#f0d040', scale=40, detail=2, rough=0.8)",
         "WAX2 = stripes('AsoOke', ['#8a1c2c', '#d9a520', '#8a1c2c', '#f1ebdd'], scale=30)"),
        ("WAX3 = noisy('WaxC', '#5a2a9a', '#20b0a0', scale=40, detail=2, rough=0.8)",
         "WAX3 = noisy('AdireB', '#2c4590', '#d6e0f2', scale=28, detail=2, rough=0.8)"),
        ("UMB = stripes('Umbrella', ['#2b6cd6', '#f4f4f0', '#2b6cd6', '#f4c430'], scale=1.3)",
         "UMB = stripes('Umbrella', ['#c8302a', '#f4f4f0', '#c8302a', '#f4f4f0'], scale=1.3)"),
    ]),
}

def patched(scene):
    """(path, text) of the Igbo scene script with the Yoruba patches for `scene` (also used by yoruba_kitchen_live.py)."""
    script, patches = PATCHES[scene]
    path = os.path.join(HERE, script)
    src = open(path, encoding='utf-8').read()
    for old, new in patches:
        if old not in src:
            raise SystemExit(f'yoruba_scene: patch not found in {script}: {old[:70]!r}')
        src = src.replace(old, new)
    return path, src


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:]
    scene, rest = argv[0], argv[1:]
    path, src = patched(scene)
    sys.argv = ['blender', '--'] + rest
    exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
