# The Kinshasa quarter (12/14, notes/lingala-plan.md): the Igbo village script with a Kinshasa look, shared by the town map
# (lingala_village.py) and the lesson backdrops (lingala_backdrops.py). Plain Python, no bpy: source() returns the patched
# text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (art/LINGALA_RESEARCH.md): pale Kinshasa sand with red laterite patches, cement-block houses painted in
# pastels (sky blue, yellow, pink, mint) with zinc roofs, mango trees + palms; the seven places:
#   1 Balabala      the street corner: a big mango tree, plastic chairs, a pousse-pousse handcart
#   2 Lopango       Koko Ndombe's compound: a block wall with a blue metal gate, his house, chairs on the veranda
#   3 school+stall  the Igbo school with the DR CONGO flag (sky blue, red diagonal with yellow borders, yellow star)
#   4 Magazini      Mama Nsimba's blue-and-yellow shop with a barred hatch of goods and a bench
#   5 Zando monene  stalls under umbrellas and a line of bright liputa wax cloths
#   6 Kuku          Mama's outdoor kitchen: a zinc shade, the makala charcoal stove with the pot, the eboko mortar for pondu
#   7 Lipanda       the festival ground: DR Congo flags on poles, a band platform with mbonda drums + a guitar amp, chairs
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Lingala patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # pale grey-beige Kinshasa sand with red laterite, pastel plaster, dark red mud
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#d9c7a2', '#c8a47e', '#b0805a', '#7d8a4a'], bump=0.25, rough=1.0),"),
    ("'plaster': tex_mat('Plaster', 'adobe', ['#dcc09a', '#c7a881'], bump=0.15),",
     "'plaster': tex_mat('Plaster', 'adobe', ['#e9e4d6', '#d6cfbe'], bump=0.15),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#e6dcc4', '#d6c8a8'], scale=0.6, bump=0.15),"),
    ("'swept': tex_mat('Swept', 'adobe', ['#e6cfa2', '#d6bb88'], scale=0.6, bump=0.12),",
     "'swept': tex_mat('Swept', 'adobe', ['#ece2c8', '#dcd0b0'], scale=0.6, bump=0.12),"),
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['plain', 'brick', 'plain', 'shack', 'plain']"),
    ("            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='tile')",
     "            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['block'], roof='zinc')"),
    ("            house(p, random.uniform(2.6, 3.2), random.uniform(2.0, 2.4), 1.9, M[wall], roof=roof)",
     "            house(p, random.uniform(2.6, 3.2), random.uniform(2.0, 2.4), 1.9, M[random.choice(PASTELS)], roof='zinc')"),
    # the Lingala pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/lingala/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/lingala/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('ln-street', (150, 606)"),
    ("('ig-obi', (420, 604)", "('ln-lopango', (420, 604)"),
    ("('ig-compound', (700, 600)", "('ln-school', (700, 600)"),
    ("('ig-shop', (760, 430)", "('ln-magazini', (760, 430)"),
    ("('ig-market', (480, 428)", "('ln-zando', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('ln-kitchen', (300, 262)"),
    ("('ig-festival', (720, 256)", "('ln-festival', (720, 256)"),
]

# Lingala builders, inserted just before the scene is built so PLACES picks them up by name.
PLACES_CODE = r'''
# ── Kinshasa places (lingala_village_src.py) ────────────────────────────────
M['skyblue'] = tex_mat('PastelBlue', 'adobe', ['#9cc9e0', '#88b8d2'], bump=0.12)
M['pyellow'] = tex_mat('PastelYellow', 'adobe', ['#efd98a', '#e2c870'], bump=0.12)
M['ppink'] = tex_mat('PastelPink', 'adobe', ['#e8b4b0', '#d9a09c'], bump=0.12)
M['pmint'] = tex_mat('PastelMint', 'adobe', ['#b4dcc0', '#a0ccae'], bump=0.12)
M['block'] = tex_mat('CementBlock', 'adobe', ['#a9a49a', '#96918a'], scale=1.4, bump=0.3)
PASTELS = ['skyblue', 'pyellow', 'ppink', 'pmint', 'plaster']
M['gate'] = mat('GateBlue', '#2a5f9e', rough=0.4, vary=0.04)
M['plastic'] = mat('PlasticChair', '#e8e6df', rough=0.35, vary=0.02)
M['plasticR'] = mat('PlasticRed', '#c0322b', rough=0.35, vary=0.02)
M['yellow'] = mat('Yellow', '#f0c419', vary=0.05)
M['green'] = mat('Green', '#2c8a4c', vary=0.05)
M['black'] = mat('Black', '#1d1a18', vary=0.03)
M['umbB'] = mat('UmbrellaBlue', '#2f6fb3', vary=0.04)
M['umbR'] = mat('UmbrellaRed', '#b8322a', vary=0.04)

def drc_flag(x, y, zc, wd=0.81, ht=0.55, name='Drc'):
    """The DR Congo flag facing -y, centre (x, zc): sky blue, a red diagonal (bottom-left to top-right) with thin yellow
    borders, a yellow five-point star in the top-left corner."""
    box((x, y, zc), (wd, 0.03, ht), mat(name + 'Blue', '#007fff', vary=0.02), bv=0)
    L = math.hypot(wd, ht); ux, uz = wd / L, ht / L; nx, nz = -uz, ux
    def band(half, yy, col, tag):
        pts = [(-L * ux + half * nx, -L * uz + half * nz), (L * ux + half * nx, L * uz + half * nz),
               (L * ux - half * nx, L * uz - half * nz), (-L * ux - half * nx, -L * uz - half * nz)]
        for edge in ((1, 0, wd / 2), (-1, 0, wd / 2), (0, 1, ht / 2), (0, -1, ht / 2)):      # clip to the flag (Sutherland-Hodgman)
            ex, ez, lim = edge; out = []
            for k in range(len(pts)):
                a, b = pts[k], pts[(k + 1) % len(pts)]
                da, db = ex * a[0] + ez * a[1] - lim, ex * b[0] + ez * b[1] - lim
                if da <= 0: out.append(a)
                if (da < 0) != (db < 0):
                    t = da / (da - db); out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
            pts = out
        vs = [(x + px, yy, zc + pz) for px, pz in pts]
        mesh_obj(name + tag, vs, [tuple(range(len(vs)))], mat(name + tag, col, vary=0.02), solid=0.003)
    band(ht * 0.19, y - 0.02, '#f7d618', 'Yel')
    band(ht * 0.13, y - 0.025, '#ce1021', 'Red')
    sx, sz, R, r = x - wd / 2 + ht * 0.22, zc + ht / 2 - ht * 0.22, ht * 0.16, ht * 0.065
    pts = []
    for n in range(10):
        a = math.pi / 2 + n * math.pi / 5
        rad = R if n % 2 == 0 else r
        pts.append((sx + rad * math.cos(a), y - 0.025, sz + rad * math.sin(a)))
    mesh_obj(name + 'Star', [(sx, y - 0.025, sz)] + pts, [(0, 1 + n, 1 + (n + 1) % 10) for n in range(10)],
             mat(name + 'Star', '#f7d618', vary=0.02), solid=0.004)

def flagpole(p, h=3.2, name='DrcPole'):
    cyl((p.x, p.y, h / 2), 0.04, h, M['cream'], verts=8)
    drc_flag(p.x + 0.45, p.y, h - 0.3, 0.8, 0.54, name)

def plastic_chair(p, m=None, rot=0.0):
    m = m or M['plastic']
    box((p.x, p.y, 0.42), (0.42, 0.42, 0.05), m, rot=rot, bv=0.02)
    bx, by = -math.sin(rot) * 0.2, math.cos(rot) * 0.2
    box((p.x + bx, p.y + by, 0.68), (0.42, 0.05, 0.5), m, rot=rot, bv=0.02)
    for dx in (-0.18, 0.18):
        for dy in (-0.18, 0.18):
            cyl((p.x + dx, p.y + dy, 0.21), 0.025, 0.42, m, verts=6)

def mango_tree(p, s=1.0):
    cyl((p.x, p.y, 1.0 * s), 0.3 * s, 2.0 * s, M['woodDark'], r2=0.2 * s, verts=10)
    for (dx, dy, dz, r) in [(0, 0, 2.9, 1.5), (0.9, 0.3, 2.6, 1.1), (-0.9, 0.2, 2.7, 1.15), (0.2, -0.8, 2.6, 1.05), (0, 0.6, 3.5, 1.0)]:
        ball((p.x + dx * s, p.y + dy * s, dz * s), (r * s, r * s, r * 0.8 * s), M['leafDark'] if r < 1.12 else M['leaf'], sub=3, lumpy=0.2)

def umbrella(p, r, top, z=2.4):
    cyl((p.x, p.y, z / 2), 0.04, z, M['cream'], verts=6)
    cyl((p.x, p.y, z), r, 0.45, top, r2=0.1, verts=16)

def place_square(c):
    """Balabala: a street corner under a big mango tree, plastic chairs, a pousse-pousse handcart."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    mango_tree(c + BACK * 1.2 - RIGHT * 0.8, 1.15)
    for k, dx in enumerate((-0.2, 0.6, 1.4)):
        plastic_chair(c + RIGHT * dx - BACK * 0.7, M['plasticR'] if k == 1 else None)
    q = c + RIGHT * 2.2 + BACK * 0.4                                                   # pousse-pousse: a flat cart on two wheels
    box((q.x, q.y, 0.62), (1.6, 0.8, 0.08), M['wood'], bv=0.01)
    for dy in (-0.45, 0.45):
        cyl((q.x, q.y + dy, 0.35), 0.35, 0.08, M['black'], rot=(math.pi / 2, 0, 0), verts=14)
    for dy in (-0.3, 0.3):
        rod((q.x - 0.8, q.y + dy, 0.62), (q.x - 1.7, q.y + dy, 0.85), 0.03, M['woodDark'], verts=6)
    palm(c - RIGHT * 2.8 + BACK * 1.6, 0.9)

def place_obi(c):
    """Lopango ya Koko: a block wall with a blue metal gate, Koko's pink house, chairs on the veranda."""
    k = c + BACK * 0.9
    box((k.x, k.y, 1.0), (3.8, 2.4, 2.0), M['ppink'], bv=0.04)
    box((k.x, k.y - 1.2 - 0.5, 2.05), (3.9, 1.1, 0.08), M['zinc'], bv=0.01)          # veranda roof on posts
    for dx in (-1.7, 1.7):
        cyl((k.x + dx, k.y - 2.15, 1.0), 0.07, 2.0, M['block'], verts=8)
    box((k.x - 0.6, k.y - 1.22, 0.9), (0.8, 0.05, 1.8), M['gate'], bv=0.01)
    window((k.x + 0.9, k.y - 1.22, 1.1), 'front', w=0.6, hgt=0.55)
    gable(k, 4.4, 3.0, 0.9, M['zinc'], 2.0)
    plastic_chair(k - BACK * 1.6 - RIGHT * 0.4)
    plastic_chair(k - BACK * 1.6 + RIGHT * 0.5, M['plasticR'])
    for sx in (-1, 1):                                                                 # the wall front with the gate between
        p = c - BACK * 1.6 + RIGHT * sx * 2.0
        box((p.x, p.y, 0.7), (2.4, 0.22, 1.4), M['block'], bv=0.02)
    g = c - BACK * 1.6
    for dx in (-0.42, 0.42):
        box((g.x + dx, g.y, 0.75), (0.8, 0.06, 1.5), M['gate'], bv=0.01)

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Mama Nsimba's magazini: blue walls, a yellow band, a barred hatch full of goods, a bench."""
    w, d, h = 2.8, 2.0, 2.3
    box((c.x, c.y, h / 2), (w, d, h), M['gate'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, h - 0.3), (w + 0.04, 0.04, 0.38), M['yellow'], bv=0)
    box((c.x, c.y, h + 0.08), (w + 0.3, d + 0.3, 0.1), M['zinc'], bv=0.02)
    box((c.x + 0.2, c.y - d / 2 - 0.02, 1.2), (1.6, 0.05, 0.9), M['woodDark'], bv=0)
    for row, z in enumerate((1.0, 1.35)):
        for k in range(5):
            col = [M['red'], M['cream'], M['yellow'], M['green']][(k + row) % 4]
            box((c.x - 0.35 + k * 0.28, c.y - d / 2 - 0.06, z), (0.2, 0.06, 0.24), col, bv=0.01)
    for k in range(6):                                                                 # the bars
        box((c.x - 0.55 + k * 0.3, c.y - d / 2 - 0.1, 1.2), (0.025, 0.025, 0.9), M['black'], bv=0)
    box((c.x + 0.2, c.y - d / 2 - 0.3, 0.68), (1.8, 0.45, 0.08), M['wood'], bv=0.02)
    box((c.x, c.y - d / 2 - 0.95, 0.4), (1.6, 0.3, 0.06), M['wood'], bv=0.01)
    for dx in (-0.65, 0.65):
        box((c.x + dx, c.y - d / 2 - 0.95, 0.2), (0.06, 0.26, 0.4), M['woodDark'], bv=0)

def place_market(c):
    """Zando monene: stalls under umbrellas and a line of bright liputa wax-print cloths."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['umbB'], 'yam')
    stall(c + RIGHT * 2.3, M['umbR'], 'pepper')
    a = c + BACK * 1.8 - RIGHT * 1.6; b = c + BACK * 1.8 + RIGHT * 1.6
    for p in (a, b):
        cyl((p.x, p.y, 1.0), 0.05, 2.0, M['woodDark'], verts=6)
    rod(tuple(a + Vector((0, 0, 1.9))), tuple(b + Vector((0, 0, 1.9))), 0.02, M['woodDark'], verts=4)
    pals = [(M['yellow'], M['gate']), (M['red'], M['yellow']), (M['green'], M['cream']), (M['gate'], M['red']), (M['pyellow'], M['green'])]
    for k in range(5):                                                                 # liputa: a base colour with big round motifs
        q = a + (b - a) * ((k + 0.5) / 5)
        base, dot = pals[k]
        box((q.x, q.y, 1.35), (0.52, 0.04, 1.05), base, bv=0)
        for r in range(3):
            for s in range(2):
                ball((q.x - 0.12 + s * 0.24, q.y - 0.03, 1.0 + r * 0.34), (0.08, 0.01, 0.08), dot, sub=1)

def place_kitchen(c):
    """Mama's kitchen: a zinc shade, the makala charcoal stove with the pot, the eboko mortar for pondu."""
    k = c + BACK * 0.9 - RIGHT * 0.6
    for dx in (-1.1, 1.1):
        for dy in (-0.7, 0.7):
            cyl((k.x + dx, k.y + dy, 1.05), 0.07, 2.1, M['woodDark'], verts=6)
    box((k.x, k.y, 2.15), (2.8, 1.9, 0.08), M['zinc'], bv=0.01)
    box((k.x, k.y + 0.75, 0.6), (2.3, 0.1, 1.2), M['pmint'], bv=0.02)                  # back wall
    f = c - BACK * 0.6 + RIGHT * 0.9                                                   # the makala: a metal brazier
    cyl((f.x, f.y, 0.2), 0.3, 0.4, M['black'], r2=0.22, verts=14)
    ball((f.x, f.y, 0.42), (0.24, 0.24, 0.05), M['fire'], sub=1)
    ball((f.x, f.y, 0.7), (0.36, 0.36, 0.28), M['pot'], sub=3)
    w = c - RIGHT * 1.6 - BACK * 0.5                                                   # eboko + pestle
    cyl((w.x, w.y, 0.3), 0.3, 0.6, M['wood'], r2=0.24, verts=16)
    cyl((w.x, w.y, 0.61), 0.28, 0.03, M['woodDark'], verts=16)
    rod((w.x - 0.05, w.y, 0.6), (w.x + 0.25, w.y + 0.1, 1.9), 0.05, M['wood'], verts=8)
    for n in range(3):                                                                 # basins of cassava leaves
        q = c + RIGHT * (1.9 + n * 0.1) + BACK * (0.3 + n * 0.5)
        cyl((q.x, q.y, 0.1), 0.3, 0.2, M['blue'], r2=0.24, verts=16)
        ball((q.x, q.y, 0.2), (0.24, 0.24, 0.07), M['leafDark'], sub=2, lumpy=0.2)
    palm(c + RIGHT * 2.6 + BACK * 1.6, 0.85)

def place_festival(c):
    """Lipanda: DR Congo flags on poles, a band platform with mbonda drums and a guitar amp, plastic chairs."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    s = c + BACK * 1.2
    box((s.x, s.y, 0.2), (3.2, 1.6, 0.4), M['wood'], bv=0.03)                         # the band platform
    for k, dx in enumerate((-0.9, -0.5)):                                              # mbonda drums
        d = s + RIGHT * dx
        cyl((d.x, d.y, 0.4 + 0.45), 0.2, 0.9, M['woodDark'], r2=0.14, verts=14)
        cyl((d.x, d.y, 1.3), 0.21, 0.03, M['skin'], verts=14)
    a = s + RIGHT * 0.8                                                                # the amp + a guitar on a stand
    box((a.x, a.y, 0.75), (0.6, 0.4, 0.7), M['black'], bv=0.03)
    g = s + RIGHT * 1.3
    ball((g.x, g.y - 0.1, 0.85), (0.2, 0.06, 0.26), M['red'], sub=2)
    rod((g.x, g.y - 0.1, 1.05), (g.x, g.y - 0.1, 1.6), 0.025, M['woodDark'], verts=6)
    flagpole(c - RIGHT * 2.6 + BACK * 0.6, name='DrcPoleA')
    flagpole(c + RIGHT * 2.2 - BACK * 0.2, name='DrcPoleB')
    for k in range(4):
        plastic_chair(c + RIGHT * (-1.2 + k * 0.8) - BACK * 1.2, M['plasticR'] if k % 2 else None)

'''


def source():
    """igbo_village.py with the Kinshasa look and places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'lingala_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    src = src.replace("    stall(c + RIGHT * 2.4 - BACK * 0.9, M['gold'], 'tomato')", "    stall(c + RIGHT * 2.4 - BACK * 0.9, M['gate'], 'tomato')", 1)
    # Kinshasa is in DR Congo: the school flies the DR Congo flag
    nga = """    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)"""
    drc = """    drc_flag(f.x + 0.47, f.y, 2.85, name='DrcSchool')"""
    if nga not in src:
        raise SystemExit('lingala_village_src: flag code not found in igbo_village.py')
    src = src.replace(nga, drc, 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
