# The Asante town (12/14, notes/twi-plan.md): the Igbo village script with a Kumasi-area look, shared by the town map
# (twi_village.py) and the lesson backdrops (twi_backdrops.py). Plain Python, no bpy: source() returns the patched
# text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (art/TWI_RESEARCH.md): red laterite earth, green forest edges; square houses with a white upper wall over
# a red-polished lower band (the old Asante style), rusty zinc roofs; more palms, round shade trees; the seven places:
#   1 Abɔnten       the street square: a huge odum tree, benches, a swept circle, an oware board on a bench
#   2 Ahemfie       the chief's palace front: white walls, red base, adinkra relief band, carved door, a state umbrella
#   3 school+stall  the Igbo school with the GHANA flag (red / gold / green, black star) and a yellow + green stall
#   4 Kiosk         Maame Esi's sea-green kiosk with a "chop bar" yellow band, a hatch of goods and a bench
#   5 Kejetia       stalls under umbrellas and a line of kente cloths (gold, green, red stripes)
#   6 Kitchen       Maame's zinc-roof kitchen shed, the pot on three stones, the tall waduro mortar + woma pestle
#   7 Akwasidae     the festival ground: big kyiniɛ umbrellas, fontomfrom + atumpan drums, a palanquin
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Twi patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # red laterite earth with green, white plaster upper walls, red-brown polished mud
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#b8704a', '#a5603c', '#8a7a44', '#6c7a3e'], bump=0.25, rough=1.0),"),
    ("'plaster': tex_mat('Plaster', 'adobe', ['#dcc09a', '#c7a881'], bump=0.15),",
     "'plaster': tex_mat('Plaster', 'adobe', ['#f0ebe0', '#e0d8c8'], bump=0.15),"),
    ("'mudDark': tex_mat('MudDark', 'adobe', ['#94603e', '#7a4c31'], bump=0.3),",
     "'mudDark': tex_mat('MudDark', 'adobe', ['#8e3a26', '#76301f'], bump=0.3),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#c98a62', '#b97a54'], scale=0.6, bump=0.15),"),
    ("'swept': tex_mat('Swept', 'adobe', ['#e6cfa2', '#d6bb88'], scale=0.6, bump=0.12),",
     "'swept': tex_mat('Swept', 'adobe', ['#d49c74', '#c48c66'], scale=0.6, bump=0.12),"),
    ("'mound': mat('Mound', '#9c4e2b', vary=0.1, scale=3),", "'mound': mat('Mound', '#8e3f24', vary=0.12, scale=3),"),   # cassava + yam mounds
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['plain', 'brick', 'plain', 'shack', 'plain']"),
    ("            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='tile')",
     "            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='zinc')"),
    ("            house(p, random.uniform(2.6, 3.2), random.uniform(2.0, 2.4), 1.9, M[wall], roof=roof)",
     "            house(p, random.uniform(2.6, 3.2), random.uniform(2.0, 2.4), 1.9, M['plaster'], roof='zinc')"),
    # the Twi pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/twi/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/twi/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('tw-street', (150, 606)"),
    ("('ig-obi', (420, 604)", "('tw-palace', (420, 604)"),
    ("('ig-compound', (700, 600)", "('tw-school', (700, 600)"),
    ("('ig-shop', (760, 430)", "('tw-kiosk', (760, 430)"),
    ("('ig-market', (480, 428)", "('tw-kejetia', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('tw-kitchen', (300, 262)"),
    ("('ig-festival', (720, 256)", "('tw-festival', (720, 256)"),
]

# Twi builders, inserted just before the scene is built so PLACES picks them up by name.
PLACES_CODE = r'''
# ── Asante places (twi_village_src.py) ─────────────────────────────────────
M['white'] = tex_mat('AsanteWhite', 'adobe', ['#f3efe4', '#e4ddcf'], bump=0.14)
M['redBase'] = mat('AsanteRed', '#8a3222', rough=0.45, vary=0.04)                 # the polished red lower wall
M['seagreen'] = mat('SeaGreen', '#3f8f7c', vary=0.05)
M['yellow'] = mat('Yellow', '#e7b928', vary=0.05)
M['green'] = mat('Green', '#2c7a3c', vary=0.05)
M['black'] = mat('Black', '#1d1a18', vary=0.03)
M['umbR'] = mat('UmbrellaRed', '#a8261f', vary=0.04)
M['umbG'] = mat('UmbrellaGold', '#d49b22', vary=0.04)

def asante_house(c, w, d, h, carved=False):
    """White upper wall over a red-polished base band, rusty zinc roof."""
    box((c.x, c.y, h / 2), (w, d, h), M['white'], bv=0.05)
    box((c.x, c.y, 0.45), (w + 0.05, d + 0.05, 0.9), M['redBase'], bv=0.03)
    box((c.x - w * 0.15, c.y - d / 2 - 0.04, h * 0.42), (0.8, 0.06, h * 0.84), M['door'], bv=0.01)
    if carved:                                                                         # adinkra relief band under the eaves
        for k in range(9):
            t = (k + 0.5) / 9
            q = (c.x - w / 2 + t * w, c.y - d / 2 - 0.04, h - 0.35)
            ball(q, (0.11, 0.03, 0.11), M['redBase'], sub=1)
            box((q[0], q[1], q[2] - 0.17), (0.04, 0.03, 0.16), M['redBase'], bv=0)
    gable(c, w + 0.6, d + 0.7, 1.0, M['zinc'], h)

def umbrella(p, r, top, z=2.6):
    cyl((p.x, p.y, z / 2), 0.05, z, M['woodDark'], verts=6)
    cyl((p.x, p.y, z), r, 0.5, top, r2=0.12, verts=20)
    for k in range(16):                                                                # the fringe
        a = k * math.tau / 16
        box((p.x + r * math.cos(a), p.y + r * math.sin(a), z - 0.12), (0.1, 0.1, 0.22), M['gold'], rot=a, bv=0)

def place_square(c):
    """Abɔnten: a swept circle under a huge odum tree, benches, an oware board."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    big_tree(c + BACK * 1.4 - RIGHT * 0.6)
    for k in range(4):
        q = c + RIGHT * (-1.9 + k * 1.3) - BACK * 0.9
        box((q.x, q.y, 0.42), (1.0, 0.32, 0.06), M['wood'], bv=0.01)
        for dx in (-0.4, 0.4):
            box((q.x + dx, q.y, 0.2), (0.06, 0.28, 0.4), M['woodDark'], bv=0)
    o = c + RIGHT * 1.9 + BACK * 0.3                                                   # oware board with its 12 cups
    box((o.x, o.y, 0.5), (0.9, 0.34, 0.12), M['woodDark'], bv=0.03)
    for r in range(2):
        for s in range(6):
            ball((o.x - 0.35 + s * 0.14, o.y - 0.07 + r * 0.14, 0.57), (0.05, 0.05, 0.02), M['pot'], sub=1)
    palm(c - RIGHT * 2.8 + BACK * 1.6, 0.9)

def place_obi(c):
    """Ahemfie: the chief's palace front, white walls over a red base, adinkra band, a state umbrella by the door."""
    asante_house(c + BACK * 0.6, 4.2, 2.6, 2.6, carved=True)
    for dx in (-1.4, 1.4):                                                             # veranda posts
        cyl((c.x + dx, c.y - 0.9, 1.2), 0.1, 2.4, M['redBase'], verts=10)
    umbrella(c + RIGHT * 2.6 - BACK * 0.4, 0.9, M['umbR'], z=2.5)
    box((c.x, c.y - 1.2, 0.08), (3.4, 1.4, 0.16), M['stone'], bv=0.02)                # the stone step

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Maame Esi's kiosk: sea-green with a yellow band, a hatch full of goods, a bench in front."""
    w, d, h = 2.8, 2.0, 2.2
    box((c.x, c.y, h / 2), (w, d, h), M['seagreen'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, h - 0.3), (w + 0.04, 0.04, 0.35), M['yellow'], bv=0)
    box((c.x, c.y, h + 0.08), (w + 0.3, d + 0.3, 0.1), M['zinc'], bv=0.02)
    box((c.x + 0.2, c.y - d / 2 - 0.02, 1.2), (1.6, 0.05, 0.9), M['woodDark'], bv=0)
    for row, z in enumerate((1.0, 1.35)):
        for k in range(5):
            col = [M['red'], M['cream'], M['blue'], M['gold']][(k + row) % 4]
            box((c.x - 0.35 + k * 0.28, c.y - d / 2 - 0.06, z), (0.2, 0.06, 0.24), col, bv=0.01)
    box((c.x + 0.2, c.y - d / 2 - 0.3, 0.68), (1.8, 0.45, 0.08), M['wood'], bv=0.02)
    box((c.x, c.y - d / 2 - 0.9, 0.4), (1.6, 0.3, 0.06), M['wood'], bv=0.01)            # bench
    for dx in (-0.65, 0.65):
        box((c.x + dx, c.y - d / 2 - 0.9, 0.2), (0.06, 0.26, 0.4), M['woodDark'], bv=0)

def place_market(c):
    """Kejetia: stalls under big umbrellas and a line of kente cloths."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['umbG'], 'yam')
    stall(c + RIGHT * 2.3, M['umbR'], 'pepper')
    a = c + BACK * 1.8 - RIGHT * 1.6; b = c + BACK * 1.8 + RIGHT * 1.6
    for p in (a, b):
        cyl((p.x, p.y, 1.0), 0.05, 2.0, M['woodDark'], verts=6)
    rod(tuple(a + Vector((0, 0, 1.9))), tuple(b + Vector((0, 0, 1.9))), 0.02, M['woodDark'], verts=4)
    for k in range(5):                                                                 # kente: narrow strips in gold, green, red, black
        q = a + (b - a) * ((k + 0.5) / 5)
        for s in range(4):
            col = [M['gold'], M['green'], M['red'], M['black']][(s + k) % 4]
            box((q.x - 0.2 + s * 0.135, q.y, 1.35), (0.13, 0.04, 1.05), col, bv=0)
            for r in range(5):
                box((q.x - 0.2 + s * 0.135, q.y - 0.025, 0.95 + r * 0.2), (0.12, 0.01, 0.05), [M['green'], M['gold'], M['black'], M['red']][(s + r) % 4], bv=0)

def place_kitchen(c):
    """Maame's kitchen: a zinc-roof shed, the soup pot on three stones, the tall waduro mortar with its woma pestle."""
    k = c + BACK * 0.9 - RIGHT * 0.6
    for dx in (-1.1, 1.1):
        for dy in (-0.7, 0.7):
            cyl((k.x + dx, k.y + dy, 1.05), 0.07, 2.1, M['woodDark'], verts=6)
    box((k.x, k.y, 2.15), (2.8, 1.9, 0.08), M['zinc'], rot=0.0, bv=0.01)
    box((k.x, k.y + 0.75, 0.6), (2.3, 0.1, 1.2), M['white'], bv=0.02)                   # back wall
    f = c - BACK * 0.6 + RIGHT * 0.9
    for n in range(3):
        a = n * math.tau / 3
        ball((f.x + 0.3 * math.cos(a), f.y + 0.3 * math.sin(a), 0.12), (0.16, 0.16, 0.14), M['stone'], sub=2)
    ball((f.x, f.y, 0.1), (0.18, 0.18, 0.06), M['fire'], sub=1)
    ball((f.x, f.y, 0.48), (0.38, 0.38, 0.3), M['pot'], sub=3)
    w = c - RIGHT * 1.6 - BACK * 0.5                                                   # waduro + woma
    cyl((w.x, w.y, 0.3), 0.32, 0.6, M['wood'], r2=0.26, verts=16)
    cyl((w.x, w.y, 0.61), 0.3, 0.03, M['woodDark'], verts=16)
    rod((w.x - 0.05, w.y, 0.6), (w.x + 0.25, w.y + 0.1, 2.1), 0.05, M['wood'], verts=8)
    for n in range(4):
        rod((f.x + 0.8, f.y - 0.5 + n * 0.12, 0.08), (f.x + 1.7, f.y - 0.3 + n * 0.12, 0.08), 0.06, M['wood'], verts=6)
    palm(c + RIGHT * 2.6 + BACK * 1.4, 0.85)

def place_festival(c):
    """Akwasidae: big kyiniɛ umbrellas, the fontomfrom and atumpan drums, a palanquin."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    umbrella(c - RIGHT * 1.7 + BACK * 1.0, 1.15, M['umbR'], z=2.9)
    umbrella(c + RIGHT * 1.5 + BACK * 1.3, 1.0, M['umbG'], z=2.7)
    for k, dx in enumerate((-0.3, 0.3)):                                               # atumpan: a pair of tall drums, one bigger
        d = c + RIGHT * (0.2 + dx) - BACK * 0.6
        hh = 1.0 if k == 0 else 0.85
        cyl((d.x, d.y, hh / 2), 0.2 if k == 0 else 0.17, hh, M['wood'], r2=0.12, verts=16)
        cyl((d.x, d.y, hh), 0.21 if k == 0 else 0.18, 0.03, M['skin'], verts=16)
    f = c - RIGHT * 2.4 - BACK * 0.8                                                   # fontomfrom: a huge drum
    cyl((f.x, f.y, 0.7), 0.4, 1.4, M['woodDark'], r2=0.3, verts=18)
    cyl((f.x, f.y, 1.41), 0.41, 0.03, M['skin'], verts=18)
    p = c + RIGHT * 2.3 - BACK * 0.7                                                   # the palanquin, set down
    box((p.x, p.y, 0.45), (1.2, 0.7, 0.4), M['umbG'], bv=0.04)
    for dy in (-0.45, 0.45):
        rod((p.x - 1.2, p.y + dy, 0.35), (p.x + 1.2, p.y + dy, 0.35), 0.04, M['woodDark'], verts=6)

'''


def source():
    """igbo_village.py with the Asante look and places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'twi_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    src = src.replace("    stall(c + RIGHT * 2.4 - BACK * 0.9, M['gold'], 'tomato')", "    stall(c + RIGHT * 2.4 - BACK * 0.9, M['teal'], 'tomato')", 1)
    # Kumasi is in Ghana: the school flies the Ghana flag (red / gold / green bands, a black star in the middle)
    nga = """    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)"""
    gha = """    for k, col in enumerate(('#ce1126', '#fcd116', '#006b3f')):
        box((f.x + 0.47, f.y, 3.033 - k * 0.183), (0.81, 0.03, 0.183), mat('GhaFlag' + str(k), col, vary=0.02), bv=0)
    sx, sz, R, r = f.x + 0.47, 2.85, 0.085, 0.034
    pts = []
    for n in range(10):
        a = math.pi / 2 + n * math.pi / 5
        rad = R if n % 2 == 0 else r
        pts.append((sx + rad * math.cos(a), f.y - 0.02, sz + rad * math.sin(a)))
    mesh_obj('GhaStar', [(sx, f.y - 0.02, sz)] + pts, [(0, 1 + n, 1 + (n + 1) % 10) for n in range(10)],
             mat('GhaStar', '#111111', vary=0.02), solid=0.004)"""
    if nga not in src:
        raise SystemExit('twi_village_src: flag code not found in igbo_village.py')
    src = src.replace(nga, gha, 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
