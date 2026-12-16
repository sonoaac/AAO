# The Swahili coast town (12/13, notes/swahili-plan.md): the Igbo village script with a Lamu / Mombasa look, shared by the
# town map (swahili_village.py) and the lesson backdrops (swahili_backdrops.py). Plain Python, no bpy: source() returns the
# patched text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (art/SWAHILI_RESEARCH.md): pale coral sand; lime-washed white coral-stone walls; makuti (palm-leaf) hip
# roofs; heavy carved doors with brass studs; many coconut palms and a few mango trees; the seven places rebuilt:
#   1 Barazani        the square: a white house front with its long stone baraza benches, a mango tree, the coffee seller's
#                     brass pot on a charcoal brazier
#   2 Nyumba ya Mzee  the elder's two-storey coral house with a carved door and brass studs, baraza benches each side
#   3 school + stall  the Igbo school with a blue + white umbrella stall
#   4 Duka            Mama Rehema's turquoise shop with a white band and a red counter
#   5 Sokoni          stalls and a line of bright kanga cloths
#   6 Jikoni kwa Mama Mama's kitchen yard: a makuti shade, a low coral wall, the three-stone hearth, the mbuzi coconut grater
#   7 Sikukuu         the festival shore: a jahazi (dhow) pulled up on the sand, the donkey-race rail, bunting
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Swahili patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # pale coral sand, white lime walls, grey-brown makuti
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#eadcb8', '#dfcca2', '#cbb88c', '#9a9a64'], bump=0.22, rough=1.0),"),
    ("'adobe': tex_mat('Adobe', 'adobe', ['#d49a62', '#bf8550'], bump=0.2),",
     "'adobe': tex_mat('Adobe', 'adobe', ['#ece6d6', '#dcd3be'], bump=0.18),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#f0e4c6', '#e6d6b0'], scale=0.6, bump=0.12),"),
    ("'thatch': tex_mat('Thatch', 'thatch', ['#c9aa6c', '#a88a52', '#6e5733'], bump=0.9),",
     "'thatch': tex_mat('Thatch', 'thatch', ['#a8956c', '#86764f', '#5c4e34'], bump=0.9),"),
    ("'mound': mat('Mound', '#9c4e2b', vary=0.1, scale=3),", "'mound': mat('Mound', '#8a6e48', vary=0.12, scale=3),"),   # cassava shamba, sandy soil
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['round', 'round', 'shack', 'round', 'adobe']"),
    ("        if kind == 'round':\n            round_hut(p)", "        if kind == 'round':\n            swahili_house(p)"),
    ("        if random.random() < 0.35:\n            palm(", "        if random.random() < 0.75:\n            palm("),
    # the Swahili pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/swahili/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/swahili/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('sw-baraza', (150, 606)"),
    ("('ig-obi', (420, 604)", "('sw-elder', (420, 604)"),
    ("('ig-compound', (700, 600)", "('sw-school', (700, 600)"),
    ("('ig-shop', (760, 430)", "('sw-shop', (760, 430)"),
    ("('ig-market', (480, 428)", "('sw-market', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('sw-kitchen', (300, 262)"),
    ("('ig-festival', (720, 256)", "('sw-festival', (720, 256)"),
]

# Swahili builders, inserted just before the scene is built so PLACES (and the background homes) pick them up by name.
PLACES_CODE = r'''
# ── Swahili places (swahili_village_src.py) ─────────────────────────────────
M['lime'] = tex_mat('Lime', 'adobe', ['#f2eee4', '#e2dccd'], bump=0.16)
M['coral'] = tex_mat('Coral', 'adobe', ['#d9cdb4', '#c4b698'], bump=0.4)
M['makuti'] = tex_mat('Makuti', 'thatch', ['#a8956c', '#86764f', '#5c4e34'], bump=0.9)
M['carved'] = tex_mat('Carved', 'plank', ['#6a4a2e', '#4e3520', '#22160c'], scale=2.4, bump=0.8)
M['brass'] = mat('Brass', '#c99a3a', rough=0.35, vary=0.04)
M['turq'] = mat('Turquoise', '#2fa6a0', vary=0.05)
M['white'] = mat('White', '#f3efe6', vary=0.03)
M['purple'] = mat('Purple', '#6b2f7a', vary=0.05)
M['sail'] = mat('Sail', '#ece2c8', vary=0.06, scale=3)

def carved_door(x, y, z0, w=0.9, h=1.7, studs=True):
    """A heavy carved Swahili door: a wide carved frame, two dark leaves and rows of brass studs."""
    box((x, y, z0 + h / 2), (w + 0.36, 0.08, h + 0.24), M['carved'], bv=0.02)                  # frame
    box((x, y - 0.03, z0 + h / 2), (w, 0.06, h), M['door'], bv=0.01)                            # leaves
    box((x, y - 0.065, z0 + h / 2), (0.04, 0.02, h), M['woodDark'], bv=0)                       # the centre post
    box((x, y - 0.03, z0 + h + 0.22), (w + 0.36, 0.1, 0.22), M['carved'], bv=0.02)              # carved lintel
    if studs:
        for row in range(4):
            for col in (-1, 1):
                for k in range(2):
                    ball((x + col * (0.15 + k * 0.2), y - 0.07, z0 + 0.35 + row * (h - 0.5) / 3), (0.04, 0.03, 0.04), M['brass'], sub=1)

def swahili_house(c, w=None, d=None, h=None, roof=True):
    """A lime-washed coral house with a makuti hip roof and a carved door."""
    w = w or random.uniform(3.0, 3.6); d = d or random.uniform(2.1, 2.5); h = h or random.uniform(1.9, 2.2)
    box((c.x, c.y, h / 2), (w, d, h), random.choice((M['lime'], M['lime'], M['coral'])), bv=0.08)
    box((c.x, c.y, 0.14), (w + 0.05, d + 0.05, 0.28), M['coral'], bv=0.03)
    if roof:
        hip(c, w + 0.6, d + 0.6, 1.3, M['makuti'], h - 0.05)
    else:
        box((c.x, c.y, h + 0.12), (w + 0.06, d + 0.06, 0.24), M['lime'], bv=0.05)
    dx = c.x - w * 0.15
    carved_door(dx, c.y - d / 2 - 0.02, 0, 0.7, 1.4, studs=False)
    window((c.x + w * 0.27, c.y - d / 2 - 0.03, h * 0.55), 'front', w=0.4, hgt=0.4)

def mango(p, s=1.0):
    """A broad, dark-leaved mango tree."""
    cyl((p.x, p.y, 0.9 * s), 0.22 * s, 1.8 * s, M['woodDark'], r2=0.15 * s, verts=8)
    for k in range(8):
        a = random.uniform(0, math.tau); rr = random.uniform(0.3, 1.2) * s
        r = random.uniform(0.75, 1.05) * s
        ball((p.x + rr * math.cos(a), p.y + rr * math.sin(a), (2.5 + random.uniform(-0.2, 0.5)) * s), (r, r, r * 0.75), M['leafDark'], sub=3, lumpy=0.12 * s)

def place_square(c):
    """Barazani: a white house front with its baraza benches, a mango tree and the coffee seller."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    g = c + BACK * 1.2
    box(tuple(g + Vector((0, 0, 1.3))), (5.6, 1.0, 2.6), M['lime'], bv=0.1)
    box(tuple(g + Vector((0, 0, 2.7))), (5.7, 1.1, 0.2), M['coral'], bv=0.05)
    carved_door(g.x, g.y - 0.52, 0, 0.9, 1.7)
    for side in (-1, 1):
        q = g + RIGHT * side * 1.8 - BACK * 0.75
        box((q.x, q.y, 0.24), (1.7, 0.5, 0.48), M['lime'], bv=0.06)
    mango(c - RIGHT * 3.2 + BACK * 0.4, 0.85)
    k = c + RIGHT * 1.2 - BACK * 1.0                                                          # coffee seller: brazier + brass pot
    cyl((k.x, k.y, 0.2), 0.22, 0.4, M['pot'], r2=0.16, verts=10)
    ball((k.x, k.y, 0.42), (0.12, 0.12, 0.06), M['fire'], sub=1)
    ball((k.x, k.y, 0.62), (0.16, 0.16, 0.2), M['brass'], sub=2)
    rod((k.x + 0.1, k.y, 0.66), (k.x + 0.36, k.y, 0.82), 0.025, M['brass'], verts=6)          # the long spout
    for j in range(3):
        cyl((k.x - 0.3 + j * 0.1, k.y - 0.35, 0.05), 0.04, 0.08, M['white'], verts=8)          # tiny cups

def place_obi(c):
    """Nyumba ya Mzee: the elder's two-storey coral house, carved door, baraza each side."""
    w, d, h = 5.0, 3.0, 4.4
    box((c.x, c.y, 0.12), (w + 0.8, d + 1.2, 0.24), M['swept'], bv=0.05)
    box((c.x, c.y + 0.2, h / 2), (w, d, h), M['lime'], bv=0.12)
    box((c.x, c.y + 0.2, h + 0.18), (w + 0.12, d + 0.12, 0.36), M['lime'], bv=0.06)
    for k in range(9):                                                                         # stepped crenels on the roof edge
        box((c.x - w / 2 + 0.3 + k * (w - 0.6) / 8, c.y + 0.2 - d / 2, h + 0.5), (0.24, 0.12, 0.28), M['lime'], bv=0.02)
    f = c.y + 0.2 - d / 2 - 0.02
    carved_door(c.x, f, 0.1, 1.2, 2.2)
    for sx in (-1, 1):
        q = Vector((c.x + sx * 1.6, f - 0.32, 0))
        box((q.x, q.y, 0.26), (1.5, 0.55, 0.52), M['lime'], bv=0.06)                            # baraza benches
        for z in (1.3, 3.2):                                                                   # shuttered windows, upper + lower
            box((c.x + sx * 1.6, f - 0.02, z), (0.7, 0.06, 0.8), M['woodDark'], bv=0.01)
            box((c.x + sx * 1.6, f - 0.05, z), (0.04, 0.03, 0.8), M['carved'], bv=0)
    box((c.x, f - 0.03, 3.3), (1.6, 0.05, 0.12), M['carved'], bv=0)                            # carved band over the door

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Mama Rehema's turquoise duka with a white band and a red counter."""
    w, d, h = 3.0, 2.2, 2.3
    box((c.x, c.y, h / 2), (w, d, h), M['turq'], bv=0.06)
    box((c.x, c.y - d / 2 - 0.02, h - 0.3), (w + 0.04, 0.04, 0.25), M['white'], bv=0)
    box((c.x, c.y, h + 0.1), (w + 0.3, d + 0.3, 0.12), M['zinc'], bv=0.02)
    box((c.x + 0.25, c.y - d / 2 - 0.02, 1.15), (1.9, 0.06, 1.0), M['woodDark'], bv=0)
    for row, z in enumerate((0.95, 1.35)):
        for k in range(6):
            col = [M['gold'], M['red'], M['white'], M['blue']][(k + row) % 4]
            box((c.x - 0.45 + k * 0.28, c.y - d / 2 - 0.08, z), (0.2, 0.08, 0.26), col, bv=0.01)
    box((c.x + 0.25, c.y - d / 2 - 0.35, 0.72), (2.3, 0.5, 0.1), M['wood'], bv=0.02)
    box((c.x + 0.25, c.y - d / 2 - 0.35, 0.36), (2.2, 0.4, 0.66), M['red'], bv=0.02)

def place_market(c):
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['teal'], 'yam')
    stall(c + RIGHT * 2.3, M['gold'], 'pepper')
    a = c + BACK * 1.8 - RIGHT * 1.6; b = c + BACK * 1.8 + RIGHT * 1.6                         # a line of kanga cloths
    for p in (a, b):
        cyl((p.x, p.y, 1.0), 0.05, 2.0, M['woodDark'], verts=6)
    rod(tuple(a + Vector((0, 0, 1.9))), tuple(b + Vector((0, 0, 1.9))), 0.02, M['woodDark'], verts=4)
    cols = [M['red'], M['gold'], M['purple'], M['turq'], M['red']]
    for k in range(5):
        q = a + (b - a) * ((k + 0.5) / 5)
        box((q.x, q.y, 1.35), (0.55, 0.04, 1.05), cols[k], bv=0)
        box((q.x, q.y - 0.025, 1.35), (0.4, 0.01, 0.75), M['white'] if k % 2 else M['blue'], bv=0)   # the kanga's centre

def place_kitchen(c):
    """Mama's kitchen yard: a makuti shade, a low coral wall, the hearth, pot and the mbuzi coconut grater."""
    w, d = 3.4, 2.6
    box((c.x, c.y + d / 2 - 0.15, 0.6), (w, 0.3, 1.2), M['coral'], bv=0.06)
    box((c.x - w / 2 + 0.15, c.y, 0.6), (0.3, d, 1.2), M['coral'], bv=0.06)
    hip(Vector((c.x - 0.4, c.y + 0.5, 0)), 2.6, 2.0, 0.7, M['makuti'], 1.9)                     # makuti shade on poles
    for dx, dy in ((-1.6, -0.4), (0.8, -0.4), (-1.6, 1.3), (0.8, 1.3)):
        cyl((c.x + dx, c.y + dy, 0.95), 0.06, 1.9, M['woodDark'], verts=6)
    f = c - BACK * 0.2 + RIGHT * 0.5
    for k in range(3):
        a = k * math.tau / 3
        ball((f.x + 0.38 * math.cos(a), f.y + 0.38 * math.sin(a), 0.18), (0.22, 0.22, 0.2), M['stone'], sub=1)
    ball((f.x, f.y, 0.35), (0.12, 0.12, 0.1), M['fire'], sub=1)
    ball((f.x, f.y, 0.62), (0.42, 0.42, 0.32), M['pot'], sub=3)
    for k in range(4):
        rod((f.x + 0.9, f.y - 0.6 + k * 0.12, 0.08), (f.x + 1.8, f.y - 0.4 + k * 0.12, 0.08), 0.06, M['wood'], verts=6)
    g = c - RIGHT * 0.9 + BACK * 0.1                                                          # mbuzi: low stool with a grating blade
    box((g.x, g.y, 0.2), (0.9, 0.25, 0.08), M['wood'], bv=0.02)
    for dx in (-0.35, 0.35):
        box((g.x + dx, g.y, 0.1), (0.08, 0.2, 0.2), M['wood'], bv=0.01)
    rod((g.x + 0.45, g.y, 0.24), (g.x + 0.65, g.y, 0.36), 0.03, M['zinc'], verts=6)
    for k in range(3):                                                                         # coconuts
        ball((g.x - 0.3 + k * 0.3, g.y - 0.45, 0.14), (0.15, 0.15, 0.14), mat('Coconut', '#6b4a2a', vary=0.15, scale=6), sub=2)
    ball((c.x + 1.2, c.y + 0.7, 0.3), (0.3, 0.3, 0.3), mat('Clay', '#9a4f2c', rough=0.7, vary=0.1), sub=2)   # water pot

def place_festival(c):
    """The festival shore: a jahazi (dhow) pulled up on the sand, the donkey-race rail, bunting."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    b = c - RIGHT * 1.4 + BACK * 0.8
    ball((b.x, b.y, 0.25), (2.4, 0.7, 0.7), M['wood'], sub=3)                                  # hull, half in the sand
    box((b.x, b.y, 0.72), (3.4, 0.9, 0.08), M['woodDark'], bv=0.02)                           # deck
    rod((b.x - 2.3, b.y, 0.6), (b.x - 2.9, b.y, 1.5), 0.08, M['woodDark'], verts=6)            # long prow
    rod((b.x + 0.2, b.y, 0.7), (b.x + 0.5, b.y, 4.4), 0.07, M['woodDark'], verts=6)            # mast, raked
    top = Vector((b.x - 1.8, b.y - 0.05, 4.6)); low = Vector((b.x + 2.0, b.y - 0.05, 1.6))      # lateen yard + sail
    rod(tuple(top), tuple(low), 0.04, M['woodDark'], verts=6)
    mesh_obj('Sail', [tuple(top), tuple(low), (b.x + 0.4, b.y - 0.05, 1.1)], [(0, 1, 2)], M['sail'], solid=0.02)
    r = c + RIGHT * 1.9 - BACK * 0.3                                                           # donkey-race rail
    for dx in (-1.0, 1.0):
        cyl(tuple(r + RIGHT * dx + Vector((0, 0, 0.55))), 0.06, 1.1, M['woodDark'], verts=6)
    rod(tuple(r - RIGHT * 1.0 + Vector((0, 0, 1.05))), tuple(r + RIGHT * 1.0 + Vector((0, 0, 1.05))), 0.05, M['wood'], verts=6)
    for k in range(2):
        q = r + RIGHT * (-0.5 + k * 1.0)
        box((q.x, q.y, 0.8), (0.6, 0.05, 0.45), [M['red'], M['turq']][k], bv=0)
    p1 = c - RIGHT * 3.4 - BACK * 0.9; p2 = c + RIGHT * 3.4 - BACK * 0.9
    for p in (p1, p2):
        cyl((p.x, p.y, 1.7), 0.07, 3.4, M['woodDark'], verts=6)
    prev = None
    for k in range(15):
        t = k / 14
        q = p1 + (p2 - p1) * t
        z = 3.3 - 0.7 * math.sin(math.pi * t)
        pt = Vector((q.x, q.y, z))
        if prev is not None:
            rod(prev, pt, 0.015, M['door'], verts=4)
        if 0 < k < 14:
            side = (p2 - p1).normalized() * 0.16
            mesh_obj('Flag', [tuple(pt - side), tuple(pt + side), (pt.x, pt.y, pt.z - 0.42)], [(0, 1, 2)],
                     [M['red'], M['gold'], M['turq']][k % 3], solid=0.02)
        prev = pt

'''


def source():
    """igbo_village.py with the Swahili look and places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'swahili_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    src = src.replace("    stall(c + RIGHT * 2.4 - BACK * 0.9, M['gold'], 'tomato')", "    stall(c + RIGHT * 2.4 - BACK * 0.9, M['blue'], 'tomato')", 1)
    # Lamu is in Kenya: the school flies the Kenyan flag (black / red / green bands with white edges), not the Nigerian one
    nga = """    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)"""
    ken = """    for k, (col, hh) in enumerate((('#141414', 0.16), ('#f4f1e8', 0.03), ('#b8222a', 0.16), ('#f4f1e8', 0.03), ('#1f7a3c', 0.16))):
        zz = 3.1 - sum(h for _, h in (('', 0.16), ('', 0.03), ('', 0.16), ('', 0.03), ('', 0.16))[:k]) - hh / 2
        box((f.x + 0.6, f.y, zz), (0.81, 0.03, hh), mat('KenyaFlag' + str(k), col, vary=0.02), bv=0)
    ball((f.x + 0.6, f.y - 0.02, 2.85), (0.09, 0.02, 0.2), mat('KenyaShield', '#b8222a', vary=0.02), sub=2)   # the shield"""
    if nga not in src:
        raise SystemExit('swahili_village_src: flag code not found in igbo_village.py')
    src = src.replace(nga, ken, 1)
    # round trees -> mango
    src = src.replace("            round_tree(p, random.uniform(0.85, 1.2))",
                      "            mango(p, random.uniform(0.8, 1.05))", 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
