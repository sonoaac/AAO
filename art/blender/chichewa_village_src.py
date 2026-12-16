# The Chichewa village near Salima, Lake Malawi (12/15, notes/chichewa-plan.md): the Igbo village script with a Malawian look,
# shared by the town map (chichewa_village.py) and the lesson backdrops (chichewa_backdrops.py). Plain Python, no bpy:
# source() returns the patched text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (art/CHICHEWA_RESEARCH.md): pale sandy lakeshore earth, burnt-brick houses with grass thatch (some tin),
# round huts, baobabs + mango trees instead of palms; the seven places:
#   1 Pamudzi        the village square by the lake: a baobab, log benches, a dugout canoe (bwato) + a fish drying rack
#   2 Bwalo          Agogo Banda's brick-and-thatch house and the swept bwalo with mats and stools under a mango tree
#   3 school+stall   the Igbo school with the MALAWI flag (black / red / green, a red rising sun on the black)
#   4 Sitolo         Mayi Phiri's brick shop with a blue-and-yellow painted front, a barred hatch of goods, a bench
#   5 Msika          stalls under umbrellas, a line of chitenje cloths, a table of drying usipa fish
#   6 Kitchen        Amayi's round kitchen hut, three stones with the mphika, the mtondo mortar, the nkhokwe granary
#   7 Tsiku la Ufulu the festival ground: Malawi flags, ng'oma drums on a platform, benches for the guests
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Chichewa patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # pale sandy lakeshore earth
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#e2c896', '#d2b27c', '#bfa06c', '#98915a'], bump=0.25, rough=1.0),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#efe0bc', '#e2cfa4'], scale=0.6, bump=0.15),"),
    ("'swept': tex_mat('Swept', 'adobe', ['#e6cfa2', '#d6bb88'], scale=0.6, bump=0.12),",
     "'swept': tex_mat('Swept', 'adobe', ['#ecd9ae', '#dcc394'], scale=0.6, bump=0.12),"),
    # burnt brick + thatch, round huts
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['brick', 'round', 'brick', 'plain', 'round']"),
    ("            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='tile')",
     "            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='thatch')"),
    # baobabs + mango trees instead of palms
    ("            palm(p, random.uniform(0.85, 1.15), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)))",
     "            (baobab if random.random() < 0.45 else mango_tree)(p, random.uniform(0.8, 1.0))"),
    # the Chichewa pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/chichewa/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/chichewa/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('ny-mudzi', (150, 606)"),
    ("('ig-obi', (420, 604)", "('ny-bwalo', (420, 604)"),
    ("('ig-compound', (700, 600)", "('ny-school', (700, 600)"),
    ("('ig-shop', (760, 430)", "('ny-sitolo', (760, 430)"),
    ("('ig-market', (480, 428)", "('ny-msika', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('ny-kitchen', (300, 262)"),
    ("('ig-festival', (720, 256)", "('ny-festival', (720, 256)"),
]

# Chichewa builders, inserted just before the scene is built so PLACES picks them up by name.
PLACES_CODE = r'''
# ── Chichewa places (chichewa_village_src.py) ───────────────────────────────
M['green'] = mat('Green', '#2c8a3c', vary=0.05)
M['yellow'] = mat('Yellow', '#f0c419', vary=0.05)
M['black'] = mat('Black', '#1d1a18', vary=0.03)
M['white'] = mat('WhitePaint', '#ece8de', vary=0.03)
M['shopBlue'] = mat('ShopBlue', '#2f6fb3', vary=0.04)
M['umbR'] = mat('UmbrellaRed', '#c8322c', vary=0.04)
M['umbB'] = mat('UmbrellaBlue', '#2f6fb3', vary=0.04)
M['clay'] = mat('ClayPot', '#8c4a2c', rough=0.7, vary=0.08)
M['reed'] = tex_mat('Reed', 'thatch', ['#d4b678', '#c9a86a', '#a8874e'], scale=2.0, bump=0.3)
M['fish'] = mat('Usipa', '#c9ccc8', rough=0.45, vary=0.1)
M['baobab'] = mat('Baobab', '#8f7e6c', vary=0.15, scale=4)

def mw_flag(x, y, zc, wd=0.84, ht=0.5, name='Mw'):
    """The Malawi flag facing -y, centre (x, zc): black / red / green stripes, a red rising sun on the black."""
    sh = ht / 3
    for k, col in enumerate(('#1d1a18', '#ce1126', '#339e35')):
        box((x, y, zc + ht / 2 - sh * (k + 0.5)), (wd, 0.03, sh), mat(name + 'S' + str(k), col, vary=0.02), bv=0)
    sx, sz, R = x, zc + ht / 2 - sh, sh * 0.42                                          # the sun rises from the red stripe
    pts = [(sx + R * math.cos(a), y - 0.025, sz + R * math.sin(a)) for a in [math.pi * n / 12 for n in range(13)]]
    mesh_obj(name + 'Sun', [(sx, y - 0.025, sz)] + pts, [(0, 1 + n, 2 + n) for n in range(12)], mat(name + 'Sun', '#ce1126', vary=0.02), solid=0.003)
    for n in range(1, 16):                                                              # rays
        a = math.pi * n / 16
        p0 = (sx + R * 1.05 * math.cos(a), y - 0.025, sz + R * 1.05 * math.sin(a))
        p1 = (sx + R * 1.6 * math.cos(a - 0.05), y - 0.025, sz + R * 1.6 * math.sin(a - 0.05))
        p2 = (sx + R * 1.6 * math.cos(a + 0.05), y - 0.025, sz + R * 1.6 * math.sin(a + 0.05))
        mesh_obj(name + 'Ray', [p0, p1, p2], [(0, 1, 2)], mat(name + 'Sun', '#ce1126'), solid=0.003)

def flagpole(p, h=3.2, name='MwPole'):
    cyl((p.x, p.y, h / 2), 0.04, h, M['cream'], verts=8)
    mw_flag(p.x + 0.46, p.y, h - 0.3, 0.84, 0.5, name)

def baobab(p, s=1.0):
    """A fat-trunked baobab (mlambe) with bare, stubby branches."""
    cyl((p.x, p.y, 1.3 * s), 0.85 * s, 2.6 * s, M['baobab'], r2=0.55 * s, verts=14)
    for k in range(6):
        a = k / 6 * math.tau + random.uniform(-0.3, 0.3)
        q = Vector((p.x + math.cos(a) * 1.6 * s, p.y + math.sin(a) * 1.6 * s, (3.2 + random.uniform(0, 0.6)) * s))
        rod((p.x, p.y, 2.5 * s), q, 0.16 * s, M['baobab'], r2=0.06 * s, verts=6)
        ball((q.x, q.y, q.z + 0.2), (0.45 * s, 0.45 * s, 0.3 * s), M['leaf'], sub=2, lumpy=0.1)

def mango_tree(p, s=1.0):
    cyl((p.x, p.y, 1.0 * s), 0.3 * s, 2.0 * s, M['woodDark'], r2=0.2 * s, verts=10)
    for (dx, dy, dz, r) in [(0, 0, 2.9, 1.5), (0.9, 0.3, 2.6, 1.1), (-0.9, 0.2, 2.7, 1.15), (0.2, -0.8, 2.6, 1.05), (0, 0.6, 3.5, 1.0)]:
        ball((p.x + dx * s, p.y + dy * s, dz * s), (r * s, r * s, r * 0.8 * s), M['leafDark'] if r < 1.12 else M['leaf'], sub=3, lumpy=0.2)

def log_bench(p, rot=0.0, L=1.6):
    box((p.x, p.y, 0.24), (L, 0.32, 0.3), M['wood'], rot=rot, bv=0.12)

def mat_on_ground(p, col, rot=0.0):
    box((p.x, p.y, 0.02), (1.0, 0.7, 0.03), col, rot=rot, bv=0)

def canoe(p, rot=0.0):
    """A dugout canoe (bwato) pulled up on the sand."""
    ball((p.x, p.y, 0.22), (1.7, 0.32, 0.24), M['woodDark'], sub=3)
    box((p.x, p.y, 0.42), (2.6, 0.36, 0.06), M['wood'], rot=rot, bv=0.02)

def fish_rack(p, n=4):
    """A low drying rack of usipa / chambo on a reed mat."""
    for dx in (-0.8, 0.8):
        for dy in (-0.35, 0.35):
            cyl((p.x + dx, p.y + dy, 0.35), 0.04, 0.7, M['woodDark'], verts=6)
    box((p.x, p.y, 0.72), (1.8, 0.9, 0.04), M['reed'], bv=0)
    for k in range(n * 3):
        ball((p.x - 0.7 + (k % n) * 0.45, p.y - 0.3 + (k // n) * 0.3, 0.76), (0.12, 0.05, 0.02), M['fish'], sub=1)

def place_square(c):
    """Pamudzi: the village square by the lake: a baobab, log benches, a dugout canoe and a fish drying rack."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    baobab(c - RIGHT * 1.0 + BACK * 0.9, 1.05)
    log_bench(c + RIGHT * 1.0 - BACK * 0.9, rot=math.radians(20))
    log_bench(c - RIGHT * 1.9 - BACK * 1.0, rot=math.radians(-15), L=1.3)
    canoe(c + RIGHT * 2.3 + BACK * 1.3)
    fish_rack(c + RIGHT * 1.6 - BACK * 0.1)

def place_obi(c):
    """Pabwalo pa Agogo: his brick house with grass thatch, the swept bwalo with mats and stools under a mango tree."""
    house(c + BACK * 1.2 + RIGHT * 0.6, 2.8, 2.2, 1.9, M['brick'], roof='thatch')
    d = c - BACK * 0.7 - RIGHT * 0.6
    cyl((d.x, d.y, 0.015), 1.8, 0.03, M['swept'], verts=32)
    mango_tree(c - RIGHT * 2.4 + BACK * 0.8, 0.95)
    mat_on_ground(d + RIGHT * 0.5, M['reed'], rot=math.radians(10))
    mat_on_ground(d - RIGHT * 0.6 - BACK * 0.3, M['reed'], rot=math.radians(-20))
    for k in range(4):
        a = k * math.tau / 4 + 0.4
        stool(d + Vector((1.25 * math.cos(a), 1.25 * math.sin(a), 0)))

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Mayi Phiri's sitolo: brick walls, a blue-and-yellow painted front, a barred hatch full of goods, a bench."""
    w, d, h = 2.8, 2.0, 2.3
    box((c.x, c.y, h / 2), (w, d, h), M['brick'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, 0.45), (w + 0.04, 0.04, 0.9), M['shopBlue'], bv=0)
    box((c.x, c.y - d / 2 - 0.02, h - 0.3), (w + 0.04, 0.04, 0.38), M['yellow'], bv=0)
    box((c.x, c.y, h + 0.08), (w + 0.3, d + 0.3, 0.1), M['zinc'], bv=0.02)
    box((c.x + 0.2, c.y - d / 2 - 0.03, 1.3), (1.6, 0.05, 0.8), M['woodDark'], bv=0)
    for row, z in enumerate((1.1, 1.45)):
        for k in range(5):
            col = [M['red'], M['cream'], M['yellow'], M['green']][(k + row) % 4]
            box((c.x - 0.35 + k * 0.28, c.y - d / 2 - 0.07, z), (0.2, 0.06, 0.24), col, bv=0.01)
    for k in range(6):                                                                 # the bars
        box((c.x - 0.55 + k * 0.3, c.y - d / 2 - 0.11, 1.3), (0.025, 0.025, 0.8), M['black'], bv=0)
    box((c.x + 0.2, c.y - d / 2 - 0.3, 0.9), (1.8, 0.45, 0.08), M['wood'], bv=0.02)
    box((c.x, c.y - d / 2 - 0.95, 0.4), (1.6, 0.3, 0.06), M['wood'], bv=0.01)
    for dx in (-0.65, 0.65):
        box((c.x + dx, c.y - d / 2 - 0.95, 0.2), (0.06, 0.26, 0.4), M['woodDark'], bv=0)

def place_market(c):
    """Msika waukulu: stalls under umbrellas, a line of chitenje cloths, a table of drying usipa."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['umbR'], 'yam')
    stall(c + RIGHT * 2.3, M['umbB'], 'pepper')
    a = c + BACK * 1.8 - RIGHT * 1.6; b = c + BACK * 1.8 + RIGHT * 1.6
    for p in (a, b):
        cyl((p.x, p.y, 1.0), 0.05, 2.0, M['woodDark'], verts=6)
    rod(tuple(a + Vector((0, 0, 1.9))), tuple(b + Vector((0, 0, 1.9))), 0.02, M['woodDark'], verts=4)
    pals = [(M['blue'], M['yellow']), (M['red'], M['cream']), (M['green'], M['gold']), (M['teal'], M['red']), (M['gold'], M['blue'])]
    for k in range(5):                                                                 # chitenje: a base colour, a border, big motifs
        q = a + (b - a) * ((k + 0.5) / 5)
        base, dot = pals[k]
        box((q.x, q.y, 1.35), (0.52, 0.04, 1.05), base, bv=0)
        box((q.x, q.y - 0.025, 0.9), (0.52, 0.01, 0.1), dot, bv=0)
        for r in range(2):
            ball((q.x, q.y - 0.03, 1.2 + r * 0.42), (0.14, 0.01, 0.14), dot, sub=1)
    fish_rack(c - BACK * 1.2, 4)

def place_kitchen(c):
    """Amayi's kitchen: the round kitchen hut, three stones with the mphika, the mtondo mortar, the nkhokwe granary."""
    round_hut(c + BACK * 1.0 - RIGHT * 0.8, 1.35, 1.7)
    f = c - BACK * 0.6 + RIGHT * 0.8                                                   # three stones + the clay pot
    for k in range(3):
        a = k * math.tau / 3
        ball((f.x + 0.3 * math.cos(a), f.y + 0.3 * math.sin(a), 0.14), (0.16, 0.16, 0.14), M['stone'], sub=2)
    ball((f.x, f.y, 0.08), (0.2, 0.2, 0.05), M['fire'], sub=1)
    ball((f.x, f.y, 0.5), (0.36, 0.36, 0.3), M['clay'], sub=3)
    w = c - RIGHT * 1.9 - BACK * 0.6                                                   # mtondo + musi (pestle)
    cyl((w.x, w.y, 0.3), 0.3, 0.6, M['wood'], r2=0.24, verts=16)
    cyl((w.x, w.y, 0.61), 0.28, 0.03, M['woodDark'], verts=16)
    rod((w.x - 0.05, w.y, 0.6), (w.x + 0.25, w.y + 0.1, 1.9), 0.05, M['wood'], verts=8)
    g = c + RIGHT * 2.3 + BACK * 1.2                                                   # nkhokwe: a woven granary on a platform
    for dx in (-0.4, 0.4):
        for dy in (-0.4, 0.4):
            cyl((g.x + dx, g.y + dy, 0.3), 0.08, 0.6, M['woodDark'], verts=6)
    box((g.x, g.y, 0.62), (1.3, 1.3, 0.08), M['wood'], bv=0.01)
    cyl((g.x, g.y, 1.2), 0.62, 1.1, M['reed'], r2=0.7, verts=20, bv=0.03)
    cyl((g.x, g.y, 2.0), 0.95, 0.7, M['thatch'], r2=0.1, verts=20)
    for n in range(2):                                                                 # clay pots by the wall
        q = c - RIGHT * (0.2 - n * 0.5) + BACK * 0.1
        ball((q.x, q.y, 0.25), (0.22, 0.22, 0.25), M['clay'], sub=3)

def place_festival(c):
    """Tsiku la Ufulu: Malawi flags on poles, ng'oma drums on a platform, benches for the guests."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    s = c + BACK * 1.2
    box((s.x, s.y, 0.2), (3.2, 1.6, 0.4), M['wood'], bv=0.03)                         # the platform
    for k, dx in enumerate((-1.0, -0.5, 0.0, 0.5)):                                    # ng'oma: drums of different sizes
        d = s + RIGHT * dx
        hgt = 0.8 - (k % 2) * 0.25
        cyl((d.x, d.y, 0.4 + hgt / 2), 0.2 - (k % 2) * 0.04, hgt, M['woodDark'], r2=0.13, verts=14)
        cyl((d.x, d.y, 0.4 + hgt + 0.01), 0.21 - (k % 2) * 0.04, 0.03, M['skin'], verts=14)
    flagpole(c - RIGHT * 2.6 + BACK * 0.6, name='MwPoleA')
    flagpole(c + RIGHT * 2.2 - BACK * 0.2, name='MwPoleB')
    log_bench(c - RIGHT * 0.9 - BACK * 1.3, L=1.5)
    log_bench(c + RIGHT * 0.9 - BACK * 1.3, L=1.5)

'''


def source():
    """igbo_village.py with the Salima lakeshore look and the Chichewa places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'chichewa_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    # the village is in Malawi: the school flies the Malawi flag
    nga = """    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)"""
    mw = """    mw_flag(f.x + 0.47, f.y, 2.85, name='MwSchool')"""
    if nga not in src:
        raise SystemExit('chichewa_village_src: flag code not found in igbo_village.py')
    src = src.replace(nga, mw, 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
