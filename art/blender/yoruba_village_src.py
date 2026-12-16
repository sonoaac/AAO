# The Yoruba town (12/11, notes/yoruba-plan.md): the Igbo village script with a Yoruba look, shared by the village map
# (yoruba_village.py) and the lesson backdrops (yoruba_backdrops.py). Plain Python, no bpy: source() returns the patched
# text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (art/YORUBA_RESEARCH.md): red laterite earth; the rust-brown zinc roofs of Ìbàdàn and the old towns;
# rectangular mud and plaster houses (no round thatch huts); and the seven places are rebuilt as Yoruba ones:
#   1 Gbàgede ìlú     the town square under a big shade tree, benches, a dùndún drum on its stand
#   2 Ààfin Ọba       the palace: a long red laterite front, a wide rust zinc roof, carved veranda posts (opó) with
#                     figure heads, a cream plinth, and the palace gate in front
#   3 school + stall  the Igbo school with a blue + white umbrella stall
#   4 Ṣọ́ọ̀bù          Ìyá Ṣọ́ọ̀bù's corner shop: pale blue walls, maroon + cream awning, green counter
#   5 Ọjà             market stalls: yams, peppers, and an àdìrẹ indigo cloth stall under red / white / blue umbrellas
#   6 ilé ìdáná       Màámi's kitchen: laterite walls and a zinc roof instead of thatch
#   7 Ọdún Egúngún    the festival ground: drums, bunting and a cloth-roofed shelter for the chiefs
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Yoruba patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # red laterite ground + rust zinc
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#d39a68', '#c4855a', '#b28e5a', '#86884a'], bump=0.25, rough=1.0),"),
    ("'zinc': tex_mat('Zinc', 'zinc', ['#9ea19c', '#8a7c6a', '#8c4f30'], bump=0.5, rough=0.55, metal=0.35),",
     "'zinc': tex_mat('Zinc', 'zinc', ['#8f5a3a', '#7a4a30', '#a66a42'], bump=0.5, rough=0.6, metal=0.25),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#e3c49a', '#d4b080'], scale=0.6, bump=0.15),"),
    # Yoruba towns: rectangular houses, zinc roofs (no thatch, no round huts)
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['plain', 'shack', 'plain', 'brick', 'plain']"),
    ("for u, v, roof, wall in homes:", "for u, v, roof, wall in [(u, v, 'zinc', w) for u, v, _r, w in homes]:"),
    # the Yoruba picture + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/yoruba/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/yoruba/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('yo-square', (150, 606)"),
    ("('ig-obi', (420, 604)", "('yo-palace', (420, 604)"),
    ("('ig-compound', (700, 600)", "('yo-school', (700, 600)"),
    ("('ig-shop', (760, 430)", "('yo-shop', (760, 430)"),
    ("('ig-market', (480, 428)", "('yo-market', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('yo-kitchen', (300, 262)"),
    ("('ig-festival', (720, 256)", "('yo-festival', (720, 256)"),
]

# Yoruba place builders, inserted just before the scene is built so PLACES picks them up by name.
PLACES_CODE = r'''
# ── Yoruba places (yoruba_village_src.py) ───────────────────────────────────
M['laterite'] = tex_mat('Laterite', 'adobe', ['#b2502c', '#9c4426'], bump=0.25)
M['plinth'] = tex_mat('Plinth', 'adobe', ['#e6dccb', '#d8ccb6'], bump=0.12)
M['indigo'] = mat('Indigo', '#1d2f6b', vary=0.12, scale=6)
M['indigoL'] = mat('IndigoLight', '#8fa6d6', vary=0.1, scale=6)
M['maroon'] = mat('Maroon', '#8a2a3a', vary=0.05)
M['paleblue'] = tex_mat('PaleBlue', 'adobe', ['#cfe3ea', '#bdd5de'], bump=0.1)
M['green'] = mat('ShopGreen', '#2f7a4a', vary=0.05)

def bench(p, length=1.8, rot=0.0):
    box((p.x, p.y, 0.4), (length, 0.36, 0.08), M['wood'], rot=rot, bv=0.02)
    for s in (-1, 1):
        dx, dy = math.cos(rot) * s * (length / 2 - 0.15), math.sin(rot) * s * (length / 2 - 0.15)
        box((p.x + dx, p.y + dy, 0.2), (0.1, 0.3, 0.4), M['woodDark'], rot=rot, bv=0.01)

def dundun(p, tilt=0.35):
    """The hourglass talking drum on a little stand."""
    for dx in (-0.25, 0.25):
        rod((p.x + dx, p.y, 0), (p.x, p.y, 0.55), 0.03, M['woodDark'], verts=5)
    a = Vector((p.x - 0.35, p.y, 0.62)); b = Vector((p.x + 0.35, p.y, 0.62 + tilt * 0.2))
    m = (a + b) / 2
    rod(a, m, 0.19, mat('Dundun', '#8a5a35', vary=0.1), r2=0.08, verts=14)
    rod(m, b, 0.08, mat('Dundun', '#8a5a35', vary=0.1), r2=0.19, verts=14)
    for q in (a, b):
        ball((q.x, q.y, q.z), (0.03, 0.19, 0.19), M['skin'], sub=1)

def place_square(c):
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    big_tree(c + RIGHT * -0.8)
    bench(c + RIGHT * 1.4 - BACK * 0.2, rot=math.radians(40))
    bench(c + RIGHT * -1.0 - BACK * 1.6, rot=math.radians(-10))
    dundun(c + RIGHT * 1.1 - BACK * 1.2)

def place_obi(c):
    """Ààfin Ọba, the palace front."""
    w, d, h = 4.8, 2.8, 2.3
    box((c.x, c.y, 0.18), (w + 0.8, d + 1.2, 0.36), M['plinth'], bv=0.05)                     # raised plinth + veranda floor
    box((c.x, c.y + 0.3, h / 2 + 0.36), (w, d - 0.6, h), M['laterite'], bv=0.06)
    box((c.x - 0.2, c.y + 0.3 - (d - 0.6) / 2 - 0.03, 0.36 + h * 0.42), (1.0, 0.06, h * 0.84), M['door'], bv=0.01)
    for k in range(6):                                                                         # carved posts with heads
        x = c.x - w / 2 + 0.2 + k * (w - 0.4) / 5
        y = c.y - d / 2 - 0.2
        cyl((x, y, 0.36 + 1.0), 0.11, 2.0, M['wood'], verts=10)
        for z in (0.9, 1.5):
            cyl((x, y, 0.36 + z), 0.14, 0.12, M['woodDark'], verts=10)
        ball((x, y, 0.36 + 2.08), (0.15, 0.15, 0.18), M['woodDark'], sub=2)
    hip(c, w + 1.5, d + 1.6, 1.4, M['zinc'], h + 0.36)
    g = c - BACK * (d / 2 + 1.6)                                                               # the gate: two pillars
    for dx in (-0.9, 0.9):
        box((g.x + dx, g.y, 0.8), (0.38, 0.38, 1.6), M['plinth'], bv=0.04)
        ball((g.x + dx, g.y, 1.7), (0.2, 0.2, 0.16), M['laterite'], sub=2)

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    w, d, h = 3.0, 2.2, 2.2
    box((c.x, c.y, h / 2), (w, d, h), M['paleblue'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, 1.25), (2.3, 0.06, 1.1), M['door'], bv=0)
    for row, z in enumerate((1.0, 1.45)):
        for k in range(7):
            col = [M['gold'], M['red'], M['cream'], M['indigo']][(k + row) % 4]
            box((c.x - 0.95 + k * 0.32, c.y - d / 2 - 0.08, z), (0.22, 0.1, 0.3), col, bv=0.01)
    box((c.x, c.y - d / 2 - 0.3, 0.75), (2.7, 0.5, 0.1), M['wood'], bv=0.02)
    box((c.x, c.y - d / 2 - 0.3, 0.38), (2.6, 0.4, 0.7), M['green'], bv=0.02)
    for k in range(8):
        box((c.x - w / 2 + 0.19 + k * (w / 8), c.y - d / 2 - 0.45, h + 0.05), (w / 8, 0.9, 0.06),
            M['maroon'] if k % 2 == 0 else M['cream'], bv=0)
    gable(c, w + 0.4, d + 0.4, 0.6, M['zinc'], h)
    box((c.x, c.y - d / 2 - 0.05, h + 0.55), (2.0, 0.08, 0.45), M['cream'], bv=0.02)

def cloth_stall(p, umb):
    box((p.x, p.y, 0.8), (1.6, 0.9, 0.08), M['wood'], bv=0.02)
    for dx, dy in ((-0.7, -0.35), (0.7, -0.35), (-0.7, 0.35), (0.7, 0.35)):
        cyl((p.x + dx, p.y + dy, 0.4), 0.05, 0.8, M['woodDark'], verts=6)
    cyl((p.x, p.y, 1.35), 0.04, 2.0, M['woodDark'], verts=6)
    cyl((p.x, p.y, 2.35), 1.35, 0.45, umb, r2=0.05, verts=12)
    for k in range(4):                                                                         # folded àdìrẹ piles
        for j in range(3):
            box((p.x - 0.55 + k * 0.37, p.y - 0.1, 0.88 + j * 0.07), (0.32, 0.5, 0.06), [M['indigo'], M['indigoL'], M['indigo']][(k + j) % 3], bv=0.01)
    box((p.x + 0.9, p.y + 0.1, 0.95), (0.05, 0.6, 1.1), M['indigo'], bv=0)                    # a cloth hung on the side

def place_market(c):
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['red'], 'yam')
    cloth_stall(c + BACK * 0.6, M['cream'])
    stall(c + RIGHT * 2.3, M['indigo'], 'pepper')

def place_kitchen(c):
    w, d = 3.0, 2.4
    box((c.x, c.y + d / 2 - 0.15, 0.9), (w, 0.3, 1.8), M['laterite'], bv=0.04)
    box((c.x - w / 2 + 0.15, c.y, 0.9), (0.3, d, 1.8), M['laterite'], bv=0.04)
    for dx, dy in ((w / 2 - 0.1, -d / 2 + 0.1), (w / 2 - 0.1, d / 2 - 0.1), (-w / 2 + 0.1, -d / 2 + 0.1)):
        cyl((c.x + dx, c.y + dy, 1.0), 0.09, 2.0, M['woodDark'], verts=8)
    gable(c, w + 0.8, d + 0.8, 0.8, M['zinc'], 1.95)
    f = c - BACK * 0.2 + RIGHT * 0.5
    for k in range(3):
        a = k * math.tau / 3
        ball((f.x + 0.38 * math.cos(a), f.y + 0.38 * math.sin(a), 0.18), (0.22, 0.22, 0.2), M['stone'], sub=1)
    ball((f.x, f.y, 0.35), (0.12, 0.12, 0.1), M['fire'], sub=1)
    ball((f.x, f.y, 0.62), (0.42, 0.42, 0.32), M['pot'], sub=3)
    for k in range(4):
        rod((f.x + 0.9, f.y - 0.6 + k * 0.12, 0.08), (f.x + 1.8, f.y - 0.4 + k * 0.12, 0.08), 0.06, M['wood'], verts=6)
    ball((c.x - 0.6, c.y + 0.5, 0.18), (0.35, 0.35, 0.18), mat('Mortar', '#6e4b34', vary=0.1), sub=2)   # the odó for ìyán

def place_festival(c):
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    b = c - RIGHT * 1.8 + BACK * 0.5                                                           # the chiefs' cloth shelter
    for dx in (-1.1, 1.1):
        for dy in (-0.5, 0.5):
            cyl((b.x + dx, b.y + dy, 1.2), 0.07, 2.4, M['woodDark'], verts=6)
    for k in range(6):
        box((b.x - 1.15 + k * 0.46 + 0.23, b.y, 2.42), (0.46, 1.25, 0.06), [M['indigo'], M['red'], M['gold']][k % 3], bv=0)
    bench(b - BACK * 0.1, length=2.0)
    d = c + RIGHT * 1.4 - BACK * 0.3
    dundun(d)
    e = d + RIGHT * 0.9
    cyl((e.x, e.y, 0.32), 0.26, 0.64, mat('Drum2', '#8a5a35', vary=0.1), r2=0.22, verts=16)
    cyl((e.x, e.y, 0.65), 0.27, 0.03, M['skin'], verts=16)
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
                     [M['red'], M['indigo'], M['gold']][k % 3], solid=0.02)
        prev = pt

'''


def source():
    """igbo_village.py with the Yoruba look and places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'yoruba_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    # keep the Igbo school + stall builder under a new name, with a blue + white umbrella
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    src = src.replace("    stall(c + RIGHT * 2.4 - BACK * 0.9, M['gold'], 'tomato')", "    stall(c + RIGHT * 2.4 - BACK * 0.9, M['blue'], 'tomato')", 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
