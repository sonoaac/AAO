# The Hausa city (12/13, notes/hausa-plan.md): the Igbo village script with a Kano-style look, shared by the town map
# (hausa_village.py) and the lesson backdrops (hausa_backdrops.py). Plain Python, no bpy: source() returns the patched
# text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (art/HAUSA_RESEARCH.md): pale Sahel sand; red-ochre mud walls; flat-roofed houses with zanko horns at
# the roof corners and raised plaster patterns (zanen gida) round the doors; neem and baobab trees, few palms; and the
# seven places are rebuilt as Hausa ones:
#   1 Ƙofar gari      the town gate: a stretch of the old red city wall with a tall arched gate, a neem tree, a bench
#   2 Gidan Sarki     the Emir's palace front: a tall decorated mud facade with zanko horns, a big arched entrance,
#                     green-and-white flags
#   3 school + stall  the Igbo school with a green + white umbrella stall
#   4 Shago           Mai Shago's corner kiosk: a mud shop with a blue door, goods in the window, a striped awning
#   5 Kasuwa          market stalls (yams, peppers) and the Kofar Mata indigo dye pits
#   6 Ɗakin girki     Inna's kitchen yard: mud walls, a zana grass-mat screen, the hearth and pot, a mortar
#   7 Hawan Sallah    the Durbar ground in front of the palace: the Emir's big state umbrella over a dais, flags,
#                     and a rail for the horses
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Hausa patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # pale Sahel sand, red-ochre mud, flat roofs (zinc kept only for the odd shack)
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#e2c28c', '#d6b27a', '#c4a46e', '#9a9058'], bump=0.25, rough=1.0),"),
    ("'adobe': tex_mat('Adobe', 'adobe', ['#d49a62', '#bf8550'], bump=0.2),",
     "'adobe': tex_mat('Adobe', 'adobe', ['#b8683e', '#a65a34'], bump=0.25),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#ead2a4', '#dec090'], scale=0.6, bump=0.15),"),
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['round', 'round', 'shack', 'round', 'adobe']"),
    ("        if kind == 'round':\n            round_hut(p)", "        if kind == 'round':\n            hausa_house(p)"),
    ("        if random.random() < 0.35:\n            palm(", "        if random.random() < 0.12:\n            palm("),
    # the Hausa pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/hausa/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/hausa/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('ha-gate', (150, 606)"),
    ("('ig-obi', (420, 604)", "('ha-palace', (420, 604)"),
    ("('ig-compound', (700, 600)", "('ha-school', (700, 600)"),
    ("('ig-shop', (760, 430)", "('ha-shop', (760, 430)"),
    ("('ig-market', (480, 428)", "('ha-market', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('ha-kitchen', (300, 262)"),
    ("('ig-festival', (720, 256)", "('ha-durbar', (720, 256)"),
]

# Hausa builders, inserted just before the scene is built so PLACES (and the background homes) pick them up by name.
PLACES_CODE = r'''
# ── Hausa places (hausa_village_src.py) ─────────────────────────────────────
M['redmud'] = tex_mat('RedMud', 'adobe', ['#a8502e', '#934428'], bump=0.3)
M['ochre'] = tex_mat('Ochre', 'adobe', ['#c98a4e', '#b87a42'], bump=0.22)
M['relief'] = tex_mat('Relief', 'adobe', ['#e8d2ae', '#dcc49c'], bump=0.1)
M['indigo'] = mat('Indigo', '#1d2f6b', vary=0.12, scale=6)
M['dyewater'] = mat('DyeWater', '#16224a', rough=0.25, vary=0.08, scale=4)
M['green'] = mat('FlagGreen', '#1f7a3e', vary=0.04)
M['white'] = mat('FlagWhite', '#f1ede2', vary=0.03)
M['zana'] = tex_mat('Zana', 'thatch', ['#d2b77a', '#b89a5c', '#8a6e3e'], bump=0.7)

def zanko(x, y, z, s=1.0):
    """The pointed horn at a roof corner."""
    cyl((x, y, z + 0.28 * s), 0.13 * s, 0.56 * s, M['adobe'], r2=0.02, verts=8)

def hausa_house(c, w=None, d=None, h=None, wall=None, relief=True):
    """Flat-roofed mud house with a parapet, zanko horns at the corners and raised patterns round the door."""
    w = w or random.uniform(3.0, 3.6); d = d or random.uniform(2.1, 2.5); h = h or random.uniform(2.0, 2.3)
    wall = wall or random.choice((M['adobe'], M['ochre'], M['redmud']))
    box((c.x, c.y, h / 2), (w, d, h), wall, bv=0.1)
    box((c.x, c.y, 0.2), (w + 0.06, d + 0.06, 0.4), M['mudDark'], bv=0.04)
    box((c.x, c.y, h + 0.14), (w + 0.08, d + 0.08, 0.28), wall, bv=0.08)                       # parapet
    for sx in (-1, 1):
        for sy in (-1, 1):
            zanko(c.x + sx * (w / 2 - 0.05), c.y + sy * (d / 2 - 0.05), h + 0.25)
    for k in range(5):                                                                         # rain spouts (beam ends)
        x = c.x - w / 2 + 0.35 + k * (w - 0.7) / 4
        rod((x, c.y - d / 2 + 0.1, h - 0.05), (x, c.y - d / 2 - 0.4, h - 0.02), 0.06, M['woodDark'], verts=6)
    dx = c.x - w * 0.15
    box((dx, c.y - d / 2 - 0.04, h * 0.36), (0.8, 0.06, h * 0.72), M['door'], bv=0.01)
    ball((dx, c.y - d / 2 - 0.04, h * 0.72), (0.4, 0.03, 0.22), M['door'], sub=2)              # the arch
    if relief:                                                                                 # zanen gida: raised patterns
        for k in range(4):
            box((dx - 0.62, c.y - d / 2 - 0.04, 0.4 + k * 0.38), (0.12, 0.04, 0.26), M['relief'], rot=math.radians(30 if k % 2 else -30), bv=0)
            box((dx + 0.62, c.y - d / 2 - 0.04, 0.4 + k * 0.38), (0.12, 0.04, 0.26), M['relief'], rot=math.radians(-30 if k % 2 else 30), bv=0)
        box((dx, c.y - d / 2 - 0.04, h * 0.9), (1.6, 0.04, 0.08), M['relief'], bv=0)
        ball((dx, c.y - d / 2 - 0.05, h * 0.9 + 0.16), (0.14, 0.02, 0.14), M['relief'], sub=1)
    window((c.x + w * 0.27, c.y - d / 2 - 0.03, h * 0.55), 'front', w=0.4, hgt=0.4)

def neem(p, s=1.0, _lean=None):
    """A dark, spreading neem tree (dogon yaro) for shade."""
    cyl((p.x, p.y, 1.0 * s), 0.2 * s, 2.0 * s, M['woodDark'], r2=0.14 * s, verts=8)
    for k in range(7):
        a = random.uniform(0, math.tau); rr = random.uniform(0.4, 1.3) * s
        r = random.uniform(0.7, 1.0) * s
        ball((p.x + rr * math.cos(a), p.y + rr * math.sin(a), (2.4 + random.uniform(-0.2, 0.4)) * s), (r, r, r * 0.6), M['leafDark'], sub=3, lumpy=0.15 * s)

def baobab(p, s=1.0):
    """A fat-trunked baobab (kuka) with bare, stubby branches."""
    cyl((p.x, p.y, 1.3 * s), 0.85 * s, 2.6 * s, mat('Baobab', '#8f7e6c', vary=0.15, scale=4), r2=0.55 * s, verts=14)
    for k in range(6):
        a = k / 6 * math.tau + random.uniform(-0.3, 0.3)
        q = Vector((p.x + math.cos(a) * 1.6 * s, p.y + math.sin(a) * 1.6 * s, (3.2 + random.uniform(0, 0.6)) * s))
        rod((p.x, p.y, 2.5 * s), q, 0.16 * s, mat('Baobab', '#8f7e6c'), r2=0.06 * s, verts=6)
        ball((q.x, q.y, q.z + 0.2), (0.45 * s, 0.45 * s, 0.3 * s), M['leaf'], sub=2, lumpy=0.1)

def place_square(c):
    """Ƙofar gari: the old city wall with its arched gate."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    g = c + BACK * 0.8
    for side in (-1, 1):
        box(tuple(g + RIGHT * side * 2.3 + Vector((0, 0, 1.5))), (2.6, 1.0, 3.0), M['redmud'], bv=0.15)
        for k in range(3):                                                                     # rounded merlons on top
            q = g + RIGHT * side * (1.4 + k * 0.9)
            ball((q.x, q.y, 3.1), (0.32, 0.45, 0.3), M['redmud'], sub=2)
    box(tuple(g + Vector((0, 0, 3.0))), (2.2, 1.1, 0.9), M['redmud'], bv=0.12)                  # the lintel over the gate
    ball(tuple(g + Vector((0, -0.56, 2.3))), (0.75, 0.05, 0.6), M['door'], sub=2)              # dark arch
    box(tuple(g + Vector((0, -0.56, 1.1))), (1.5, 0.05, 2.2), M['door'], bv=0)
    for k in range(3):
        box(tuple(g + Vector((-0.8 + k * 0.8, -0.58, 3.25))), (0.3, 0.04, 0.3), M['relief'], rot=math.radians(45), bv=0)
    neem(c + RIGHT * -2.2 - BACK * 0.9, 0.9)
    box(tuple(c + RIGHT * 1.6 - BACK * 0.8 + Vector((0, 0, 0.22))), (1.8, 0.45, 0.44), M['wood'], rot=math.radians(30), bv=0.12)

def place_obi(c):
    """Gidan Sarki, the Emir's palace front."""
    w, d, h = 5.2, 3.0, 3.0
    box((c.x, c.y, 0.15), (w + 0.6, d + 1.0, 0.3), M['swept'], bv=0.05)
    box((c.x, c.y + 0.2, h / 2 + 0.3), (w, d - 0.4, h), M['ochre'], bv=0.12)
    box((c.x, c.y + 0.2, h + 0.45), (w + 0.1, d - 0.3, 0.3), M['ochre'], bv=0.08)
    for sx in (-1, 1):
        for sy in (-1, 1):
            zanko(c.x + sx * (w / 2 - 0.05), c.y + 0.2 + sy * ((d - 0.4) / 2 - 0.05), h + 0.6, 1.5)
    f = c.y + 0.2 - (d - 0.4) / 2 - 0.04
    box((c.x, c.y - (d - 0.4) / 2 - 0.25, h / 2 + 0.95), (2.0, 0.6, h + 1.3), M['ochre'], bv=0.1)  # tall entrance block
    for sx in (-1, 1):
        zanko(c.x + sx * 0.9, c.y - (d - 0.4) / 2 - 0.25, h + 1.6, 1.6)
    ff = c.y - (d - 0.4) / 2 - 0.57
    box((c.x, ff, 1.1), (1.1, 0.05, 1.6), M['door'], bv=0)
    ball((c.x, ff, 1.9), (0.55, 0.04, 0.45), M['door'], sub=2)
    for k in range(5):                                                                         # raised patterns on the gate tower
        z = 2.6 + k * 0.32
        box((c.x, ff - 0.01, z), (1.4 - k * 0.16, 0.04, 0.08), M['relief'], bv=0)
    for sx in (-1, 1):
        for k in range(3):
            q = Vector((c.x + sx * (1.6 + k * 0.7), f, 1.2 + (k % 2) * 0.6))
            ball((q.x, q.y, q.z), (0.22, 0.03, 0.22), M['relief'], sub=1)
            box((q.x, q.y, q.z - 0.45), (0.06, 0.04, 0.5), M['relief'], bv=0)
    for sx in (-1, 1):                                                                         # green + white flags
        p = Vector((c.x + sx * 1.4, ff - 0.5, 0))
        cyl((p.x, p.y, 1.8), 0.04, 3.6, M['woodDark'], verts=6)
        box((p.x + sx * 0.4, p.y, 3.3), (0.8, 0.03, 0.5), M['green'], bv=0)
        box((p.x + sx * 0.4, p.y, 2.95), (0.8, 0.03, 0.2), M['white'], bv=0)

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Mai Shago's kiosk."""
    hausa_house(c, 3.0, 2.2, 2.2, M['ochre'], relief=False)
    box((c.x + 0.25, c.y - 1.12, 1.15), (1.9, 0.06, 1.0), M['blue'], bv=0)
    for row, z in enumerate((0.95, 1.35)):
        for k in range(6):
            col = [M['gold'], M['red'], M['white'], M['indigo']][(k + row) % 4]
            box((c.x - 0.45 + k * 0.28, c.y - 1.18, z), (0.2, 0.08, 0.26), col, bv=0.01)
    box((c.x + 0.25, c.y - 1.45, 0.72), (2.3, 0.5, 0.1), M['wood'], bv=0.02)
    box((c.x + 0.25, c.y - 1.45, 0.36), (2.2, 0.4, 0.66), M['blue'], bv=0.02)
    for k in range(8):
        box((c.x - 1.3 + k * 0.38, c.y - 1.6, 2.15), (0.38, 0.9, 0.05), M['green'] if k % 2 == 0 else M['white'], rot=0, bv=0)

def dye_pit(p):
    cyl((p.x, p.y, 0.08), 0.62, 0.16, M['relief'], verts=20)
    cyl((p.x, p.y, 0.12), 0.48, 0.1, M['dyewater'], verts=20)

def place_market(c):
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['green'], 'yam')
    stall(c + RIGHT * 2.3, M['gold'], 'pepper')
    for k, q in enumerate((c + BACK * 0.9 - RIGHT * 0.7, c + BACK * 0.9 + RIGHT * 0.7, c + BACK * 2.1)):   # Kofar Mata pits
        dye_pit(q)
    for k in range(3):                                                                         # dyed cloth drying on a line
        q = c + BACK * 2.2 + RIGHT * (1.3 + k * 0.4)
        box((q.x, q.y, 1.0), (0.32, 0.05, 1.1), [M['indigo'], mat('IndigoLight', '#8fa6d6'), M['indigo']][k], bv=0)
    rod(tuple(c + BACK * 2.2 + RIGHT * 1.0 + Vector((0, 0, 1.6))), tuple(c + BACK * 2.2 + RIGHT * 2.5 + Vector((0, 0, 1.6))), 0.02, M['woodDark'], verts=4)

def place_kitchen(c):
    """Inna's kitchen yard: mud walls, a zana mat screen, hearth, pot and mortar."""
    w, d = 3.4, 2.6
    box((c.x, c.y + d / 2 - 0.15, 0.85), (w, 0.3, 1.7), M['redmud'], bv=0.06)
    box((c.x - w / 2 + 0.15, c.y, 0.85), (0.3, d, 1.7), M['redmud'], bv=0.06)
    for k in range(5):                                                                         # zana grass-mat screen
        box((c.x + w / 2 - 0.1, c.y - d / 2 + 0.3 + k * 0.5, 0.9), (0.08, 0.5, 1.8), M['zana'], bv=0.01)
    for sx in (-1,):
        zanko(c.x + sx * (w / 2 - 0.15), c.y + d / 2 - 0.15, 1.7)
    box((c.x - 0.6, c.y + 0.6, 1.9), (2.0, 1.4, 0.1), M['zana'], bv=0.02)                      # a mat shade on poles
    for dx, dy in ((0.35, -0.05), (0.35, 1.25)):
        cyl((c.x + dx, c.y + dy, 0.95), 0.06, 1.9, M['woodDark'], verts=6)
    f = c - BACK * 0.2 + RIGHT * 0.5
    for k in range(3):
        a = k * math.tau / 3
        ball((f.x + 0.38 * math.cos(a), f.y + 0.38 * math.sin(a), 0.18), (0.22, 0.22, 0.2), M['stone'], sub=1)
    ball((f.x, f.y, 0.35), (0.12, 0.12, 0.1), M['fire'], sub=1)
    ball((f.x, f.y, 0.62), (0.42, 0.42, 0.32), M['pot'], sub=3)
    for k in range(4):
        rod((f.x + 0.9, f.y - 0.6 + k * 0.12, 0.08), (f.x + 1.8, f.y - 0.4 + k * 0.12, 0.08), 0.06, M['wood'], verts=6)
    m = c - RIGHT * 0.7 + BACK * 0.2                                                           # turmi (mortar) + taɓarya (pestle)
    cyl((m.x, m.y, 0.3), 0.26, 0.6, M['woodDark'], r2=0.2, verts=12)
    rod((m.x, m.y, 0.5), (m.x + 0.2, m.y + 0.1, 1.9), 0.05, M['wood'], verts=6)
    ball((c.x + 1.2, c.y + 0.7, 0.3), (0.3, 0.3, 0.3), mat('Clay', '#9a4f2c', rough=0.7, vary=0.1), sub=2)   # water pot (tulu)

def place_festival(c):
    """The Durbar ground: the Emir's state umbrella over a dais, flags and a hitching rail for the horses."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    b = c - RIGHT * 1.6 + BACK * 0.6
    box((b.x, b.y, 0.15), (2.0, 1.4, 0.3), M['relief'], bv=0.04)                                # dais
    box((b.x, b.y + 0.3, 0.55), (0.8, 0.5, 0.5), M['red'], bv=0.04)                             # the seat
    cyl((b.x + 0.3, b.y, 1.6), 0.05, 3.0, M['woodDark'], verts=6)                              # the state umbrella
    cyl((b.x + 0.3, b.y, 3.1), 1.4, 0.4, mat('Umbrella', '#7a1f3a', vary=0.05), r2=0.1, verts=16)
    for k in range(16):                                                                        # fringe
        a = k / 16 * math.tau
        box((b.x + 0.3 + 1.38 * math.cos(a), b.y + 1.38 * math.sin(a), 2.78), (0.12, 0.12, 0.22), M['gold'], bv=0)
    r = c + RIGHT * 1.6 - BACK * 0.2                                                           # hitching rail
    for dx in (-1.0, 1.0):
        cyl(tuple(r + RIGHT * dx + Vector((0, 0, 0.55))), 0.06, 1.1, M['woodDark'], verts=6)
    rod(tuple(r - RIGHT * 1.0 + Vector((0, 0, 1.05))), tuple(r + RIGHT * 1.0 + Vector((0, 0, 1.05))), 0.05, M['wood'], verts=6)
    for k in range(2):                                                                         # bright saddle cloths on the rail
        q = r + RIGHT * (-0.5 + k * 1.0)
        box((q.x, q.y, 0.8), (0.6, 0.05, 0.45), [M['green'], M['red']][k], bv=0)
    p1 = c - RIGHT * 3.4 - BACK * 0.6; p2 = c + RIGHT * 3.4 - BACK * 0.6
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
                     [M['green'], M['white'], M['red']][k % 3], solid=0.02)
        prev = pt

'''


def source():
    """igbo_village.py with the Hausa look and places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'hausa_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    src = src.replace("    stall(c + RIGHT * 2.4 - BACK * 0.9, M['gold'], 'tomato')", "    stall(c + RIGHT * 2.4 - BACK * 0.9, M['teal'], 'tomato')", 1)
    # round trees -> neem / baobab
    src = src.replace("            round_tree(p, random.uniform(0.85, 1.2))",
                      "            (baobab if random.random() < 0.25 else neem)(p, random.uniform(0.85, 1.1))", 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
