# The Mooré town (a Mossi town near Ouagadougou, 12/17, notes/moore-plan.md): the Igbo village script with a Mossi
# look, shared by the town map (moore_village.py) and the lesson backdrops (moore_backdrops.py). Plain Python, no bpy:
# source() returns the patched text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (notes/moore-plan.md): red laterite earth, round banco huts with conical thatch + flat-roofed banco
# houses with zinc, baobabs + shea (karité) trees instead of palms, a millet granary; the seven places:
#   1 Tẽn-sʋka        the middle of town under a baobab: benches, a tea table, a moto parked
#   2 Na-yiri         the chief's courtyard: a banco wall, round huts, the chief's flat-roofed house, a parasol, bendre drums
#   3 school+stall    the Igbo school with the BURKINA FASO flag (red over green, a yellow star)
#   4 Salif bitga     Salif's kiosk: a green-and-yellow front, a red band, shelves of goods, a bench
#   5 Raag-kãsenga    stalls under umbrellas, a line of Faso Dan Fani cloth, baskets of millet + onions
#   6 Ma sɛgl roogo   Ma's courtyard kitchen: three stones + the pot, the mortar + pestle, a woven granary, a jar
#   7 Kibsa           the harvest feast: millet sheaves + a granary, bendre drums, a chief's parasol, Burkina flags
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Mooré patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # red laterite earth
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#c9845a', '#b8744c', '#a8805a', '#86804a'], bump=0.25, rough=1.0),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#d89a70', '#c88a62'], scale=0.6, bump=0.15),"),
    ("'swept': tex_mat('Swept', 'adobe', ['#e6cfa2', '#d6bb88'], scale=0.6, bump=0.12),",
     "'swept': tex_mat('Swept', 'adobe', ['#dca47a', '#cc946a'], scale=0.6, bump=0.12),"),
    # banco (red-ochre mud) walls
    ("'adobe': tex_mat('Adobe', 'adobe', ['#d49a62', '#bf8550'], bump=0.2),",
     "'adobe': tex_mat('Adobe', 'adobe', ['#b86a40', '#a45c36'], bump=0.22),"),
    # round thatch huts + banco houses, no brick
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['round', 'adobe', 'round', 'shack', 'plain']"),
    ("            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='tile')",
     "            round_hut(p, random.uniform(1.2, 1.4), 1.7)"),
    # baobabs + shea trees instead of palms
    ("            palm(p, random.uniform(0.85, 1.15), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)))",
     "            (baobab if random.random() < 0.4 else shea)(p, random.uniform(0.8, 1.0))"),
    # a millet field instead of the yam mounds
    ("'mound': mat('Mound', '#9c4e2b', vary=0.1, scale=3),", "'mound': mat('Mound', '#c8a45a', vary=0.1, scale=3),"),
    # the school compound wall in banco
    ("box((p.x, p.y, h / 2), (sx, sy, h), mat('CompoundWall', '#c27a4b'), bv=0.04)",
     "box((p.x, p.y, h / 2), (sx, sy, h), mat('CompoundWall', '#b06440'), bv=0.04)"),
    # the Mooré pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/moore/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/moore/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('mo-tensuka', (150, 606)"),
    ("('ig-obi', (420, 604)", "('mo-nayiri', (420, 604)"),
    ("('ig-compound', (700, 600)", "('mo-lekolle', (700, 600)"),
    ("('ig-shop', (760, 430)", "('mo-bitga', (760, 430)"),
    ("('ig-market', (480, 428)", "('mo-raaga', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('mo-segl', (300, 262)"),
    ("('ig-festival', (720, 256)", "('mo-kibsa', (720, 256)"),
]

PLACES_CODE = r'''
# ── Mooré places (moore_village_src.py) ─────────────────────────────────────
M['bfRed'] = mat('BfRed', '#d8262a', vary=0.03)
M['bfGreen'] = mat('BfGreen', '#1f8a3a', vary=0.03)
M['yellow'] = mat('Yellow', '#f2c21e', vary=0.05)
M['umbR'] = mat('UmbrellaRed', '#c8322c', vary=0.04)
M['umbG'] = mat('UmbrellaGreen', '#2f8a4c', vary=0.04)
M['clay'] = mat('ClayPot', '#8c4a2c', rough=0.7, vary=0.08)
M['millet'] = mat('Millet', '#d8b462', rough=0.8, vary=0.1, scale=4)
M['onion'] = mat('Onion', '#b85a6a', rough=0.5, vary=0.08)
M['bark'] = mat('BaobabBark', '#8a7a68', vary=0.12, scale=4)
M['sheaBark'] = mat('SheaBark', '#4a3a2c', vary=0.12, scale=4)
M['metal'] = mat('Metal', '#3a3d40', rough=0.5, vary=0.05)
M['basket'] = tex_mat('Basket', 'thatch', ['#d4b678', '#c9a86a', '#a8874e'], scale=2.0, bump=0.3)
M['banco'] = tex_mat('Banco', 'adobe', ['#b86a40', '#a45c36'], bump=0.22)

def bf_flag(x, y, zc, wd=0.84, ht=0.56, name='Bf'):
    """The Burkina Faso flag facing -y, centre (x, zc): red over green, a yellow five-pointed star in the middle."""
    box((x, y, zc + ht / 4), (wd, 0.03, ht / 2), mat(name + 'Red', '#d8262a', vary=0.02), bv=0)
    box((x, y, zc - ht / 4), (wd, 0.03, ht / 2), mat(name + 'Green', '#1f8a3a', vary=0.02), bv=0)
    R, r = ht * 0.26, ht * 0.1
    pts = []
    for n in range(10):
        a = math.pi / 2 + n * math.pi / 5
        rr = R if n % 2 == 0 else r
        pts.append((x + rr * math.cos(a), y - 0.025, zc + rr * math.sin(a)))
    mesh_obj(name + 'Star', [(x, y - 0.025, zc)] + pts, [(0, 1 + n, 1 + (n + 1) % 10) for n in range(10)], mat(name + 'Star', '#f2c21e', vary=0.0), solid=0.003)

def flagpole(p, h=3.2, name='BfPole'):
    cyl((p.x, p.y, h / 2), 0.04, h, M['cream'], verts=8)
    bf_flag(p.x + 0.46, p.y, h - 0.32, 0.84, 0.56, name)

def baobab(p, s=1.0):
    """A baobab (tʋʋlga): a fat grey bottle trunk, short thick branches, a thin crown."""
    cyl((p.x, p.y, 1.3 * s), 0.75 * s, 2.6 * s, M['bark'], r2=0.5 * s, verts=16)
    top = Vector((p.x, p.y, 2.6 * s))
    for k in range(6):
        a = k / 6 * math.tau + random.uniform(-0.3, 0.3)
        q = Vector((top.x + math.cos(a) * 1.2 * s, top.y + math.sin(a) * 1.2 * s, 3.3 * s + random.uniform(0, 0.4) * s))
        rod(tuple(top), tuple(q), 0.2 * s, M['bark'], r2=0.08 * s, verts=8)
        ball(tuple(q + Vector((0, 0, 0.2 * s))), (0.6 * s, 0.6 * s, 0.35 * s), M['leaf'], sub=2, lumpy=0.25)

def shea(p, s=1.0):
    """A shea tree (taaŋga): a dark rough trunk and a round dense crown."""
    cyl((p.x, p.y, 0.9 * s), 0.16 * s, 1.8 * s, M['sheaBark'], r2=0.12 * s, verts=8)
    for (dx, dy, dz, r) in [(0, 0, 2.5, 1.2), (0.6, 0.3, 2.2, 0.8), (-0.6, -0.2, 2.3, 0.85), (0.1, -0.6, 2.7, 0.75)]:
        ball((p.x + dx * s, p.y + dy * s, dz * s), (r * s, r * s, r * 0.8 * s), M['leafDark'] if r < 1.0 else M['leaf'], sub=3, lumpy=0.22)

def bench(p, rot=0.0, L=1.6):
    box((p.x, p.y, 0.42), (L, 0.36, 0.06), M['wood'], rot=rot, bv=0.01)
    for t in (-0.4, 0.4):
        q = Vector((p.x + math.cos(rot) * t * L, p.y + math.sin(rot) * t * L, 0))
        box((q.x, q.y, 0.2), (0.06, 0.32, 0.4), M['woodDark'], rot=rot, bv=0)

def moto(p, rot=0.0):
    """A little moto (motor-bike): two wheels, a seat, handlebars."""
    ca, sa = math.cos(rot), math.sin(rot)
    def at(dx, z): return (p.x + ca * dx, p.y + sa * dx, z)
    for dx in (-0.55, 0.55):
        cyl(at(dx, 0.3), 0.3, 0.1, M['metal'], verts=16, rot=(math.radians(90), 0, rot))
    box(at(0, 0.55), (1.0, 0.22, 0.2), M['bfRed'], rot=rot, bv=0.04)
    box(at(-0.15, 0.72), (0.6, 0.24, 0.08), M['pot'], rot=rot, bv=0.03)
    rod(at(0.5, 0.55), at(0.42, 1.0), 0.03, M['metal'], verts=6)
    box(at(0.42, 1.0), (0.06, 0.6, 0.04), M['metal'], rot=rot, bv=0)

def granary(c, r=0.75, h=1.6):
    """A woven millet granary (bʋʋdu) on stones, with a conical thatch lid."""
    for k in range(4):
        a = k * math.tau / 4 + 0.4
        cyl((c.x + 0.45 * r * math.cos(a), c.y + 0.45 * r * math.sin(a), 0.15), 0.14, 0.3, M['stone'], verts=8)
    cyl((c.x, c.y, 0.3 + h / 2), r, h, M['basket'], r2=r * 0.9, verts=20)
    cyl((c.x, c.y, 0.3 + h + 0.4), r + 0.25, 0.8, M['thatch'], r2=0.08, verts=20)

def bendre(p, rad=0.32):
    """The bendre calabash drum: a big round gourd with skin on top."""
    ball((p.x, p.y, rad), (rad, rad, rad * 0.95), mat('BendreGourd', '#b8862a', vary=0.05), sub=3)
    cyl((p.x, p.y, rad * 1.55), rad * 0.8, 0.02, M['skin'], verts=16)

def parasol(p, h=2.4, col=None):
    """The chief's parasol: a tall pole and a wide round shade."""
    cyl((p.x, p.y, h / 2), 0.04, h, M['woodDark'], verts=6)
    cyl((p.x, p.y, h), 1.0, 0.25, col or M['bfRed'], r2=0.1, verts=18)
    cyl((p.x, p.y, h - 0.15), 1.02, 0.08, M['yellow'], verts=18)

def compound_wall(c, w, d, h=1.2, gap=1.2):
    """A low banco wall round a compound, open at the front."""
    box((c.x, c.y + d / 2, h / 2), (w, 0.2, h), M['banco'], bv=0.05)
    for sgn in (-1, 1):
        box((c.x + sgn * w / 2, c.y, h / 2), (0.2, d, h), M['banco'], bv=0.05)
        seg = (w - gap) / 2
        box((c.x + sgn * (gap / 2 + seg / 2), c.y - d / 2, h / 2), (seg, 0.2, h), M['banco'], bv=0.05)

def place_square(c):
    """Tẽn-sʋka: the middle of town under a baobab: benches, a tea table, a moto parked."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    baobab(c - RIGHT * 1.1 + BACK * 1.0, 0.9)
    bench(c + RIGHT * 0.6 - BACK * 0.8, rot=math.radians(15))
    bench(c - RIGHT * 1.9 - BACK * 0.9, rot=math.radians(-15), L=1.3)
    t = c - RIGHT * 0.4 - BACK * 0.1                                                   # the tea table: a kettle + glasses
    box((t.x, t.y, 0.5), (0.7, 0.5, 0.05), M['wood'], bv=0.01)
    for dx in (-0.3, 0.3):
        for dy in (-0.2, 0.2):
            cyl((t.x + dx, t.y + dy, 0.25), 0.03, 0.5, M['woodDark'], verts=6)
    cyl((t.x - 0.15, t.y, 0.62), 0.09, 0.18, M['bfGreen'], r2=0.06, verts=12)
    for k in range(3):
        cyl((t.x + 0.05 + k * 0.1, t.y - 0.1, 0.57), 0.03, 0.08, M['glass'], verts=8)
    moto(c + RIGHT * 2.2 + BACK * 0.8, rot=math.radians(20))

def place_obi(c):
    """Na-yiri: the chief's courtyard: a banco wall, round huts, the chief's flat-roofed house, a parasol, bendre drums."""
    compound_wall(c + BACK * 0.6, 6.4, 3.8, 1.1, 1.6)
    adobe_house(c + BACK * 1.6 + RIGHT * 0.6, 3.2, 1.6, 2.2)
    round_hut(c - RIGHT * 2.2 + BACK * 1.4, 1.0, 1.5)
    round_hut(c + RIGHT * 2.5 + BACK * 1.2, 0.9, 1.4)
    parasol(c - RIGHT * 0.6 + BACK * 0.0, 2.3)
    for k in range(3):
        stool(c + RIGHT * (k - 1) * 0.9 - BACK * 0.9)
    bendre(c + RIGHT * 1.6 - BACK * 0.5, 0.3)
    bendre(c + RIGHT * 2.2 - BACK * 0.3, 0.26)

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Salif bitga: Salif's kiosk: a green-and-yellow front, a red band, shelves of goods, a bench."""
    w, d, h = 2.8, 2.0, 2.3
    box((c.x, c.y, h / 2), (w, d, h), M['bfGreen'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, 0.4), (w + 0.04, 0.04, 0.8), M['bfRed'], bv=0)
    box((c.x, c.y - d / 2 - 0.02, h - 0.2), (w + 0.04, 0.04, 0.3), M['yellow'], bv=0)
    box((c.x, c.y, h + 0.08), (w + 0.3, d + 0.4, 0.1), M['zinc'], bv=0.01)
    box((c.x + 0.2, c.y - d / 2 - 0.03, 1.35), (1.6, 0.05, 0.8), M['woodDark'], bv=0)
    for row, z in enumerate((1.15, 1.5)):
        for k in range(5):
            col = [M['umbR'], M['cream'], M['yellow'], M['blue']][(k + row) % 4]
            box((c.x - 0.35 + k * 0.28, c.y - d / 2 - 0.07, z), (0.2, 0.06, 0.24), col, bv=0.01)
    box((c.x + 0.2, c.y - d / 2 - 0.3, 0.9), (1.8, 0.45, 0.08), M['wood'], bv=0.02)
    bench(c - BACK * (d / 2 + 0.95), L=1.6)

def place_market(c):
    """Raag-kãsenga: stalls under umbrellas, a line of Faso Dan Fani cloth, baskets of millet + onions."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['umbR'], 'yam')
    stall(c + RIGHT * 2.3, M['umbG'], 'pepper')
    a = c + BACK * 1.8 - RIGHT * 1.6; b = c + BACK * 1.8 + RIGHT * 1.6
    for p in (a, b):
        cyl((p.x, p.y, 1.0), 0.05, 2.0, M['woodDark'], verts=6)
    rod(tuple(a + Vector((0, 0, 1.9))), tuple(b + Vector((0, 0, 1.9))), 0.02, M['woodDark'], verts=4)
    pals = [(M['blue'], M['cream'], M['bfRed']), (M['bfRed'], M['yellow'], M['pot']), (M['bfGreen'], M['cream'], M['yellow']),
            (M['cream'], M['pot'], M['bfRed']), (M['gold'], M['bfRed'], M['blue'])]
    for k in range(5):                                                                 # Faso Dan Fani: woven stripes
        q = a + (b - a) * ((k + 0.5) / 5)
        for j in range(6):
            box((q.x - 0.22 + j * 0.088, q.y, 1.35), (0.088, 0.04, 1.05), pals[k][j % 3], bv=0)
    for k in range(4):                                                                 # baskets of millet and onions
        g = c - BACK * 1.2 + RIGHT * (-1.2 + k * 0.8)
        cyl((g.x, g.y, 0.18), 0.32, 0.36, M['basket'], r2=0.26, verts=16)
        if k % 2 == 0:
            ball((g.x, g.y, 0.38), (0.28, 0.28, 0.1), M['millet'], sub=2)
        else:
            for j in range(5):
                ball((g.x + (j % 3 - 1) * 0.12, g.y + (j // 3 - 0.5) * 0.12, 0.42), (0.08, 0.08, 0.07), M['onion'], sub=1)

def place_kitchen(c):
    """Ma sɛgl roogo: Ma's courtyard kitchen: three stones + the pot, the mortar + pestle, a woven granary, a water jar."""
    round_hut(c + BACK * 1.3 - RIGHT * 0.8, 1.15, 1.6)
    f = c - BACK * 0.6 + RIGHT * 0.6                                                   # three stones, the fire, the pot
    for k in range(3):
        a = k * math.tau / 3
        ball((f.x + 0.28 * math.cos(a), f.y + 0.28 * math.sin(a), 0.12), (0.14, 0.14, 0.13), M['stone'], sub=2)
    ball((f.x, f.y, 0.08), (0.18, 0.18, 0.05), M['fire'], sub=1)
    cyl((f.x, f.y, 0.42), 0.32, 0.38, M['pot'], r2=0.26, verts=18)
    w = c - RIGHT * 1.9 - BACK * 0.6                                                   # the mortar + pestle
    cyl((w.x, w.y, 0.3), 0.3, 0.6, M['wood'], r2=0.24, verts=16)
    cyl((w.x, w.y, 0.61), 0.28, 0.03, M['woodDark'], verts=16)
    rod((w.x - 0.05, w.y, 0.6), (w.x + 0.25, w.y + 0.1, 1.9), 0.05, M['wood'], verts=8)
    granary(c + RIGHT * 2.0 + BACK * 1.0, 0.7, 1.4)
    j = c - RIGHT * 0.6 + BACK * 0.1                                                   # the clay water jar (canari)
    ball((j.x, j.y, 0.35), (0.3, 0.3, 0.35), M['clay'], sub=3)
    cyl((j.x, j.y, 0.7), 0.12, 0.08, M['clay'], verts=12)

def place_festival(c):
    """Kibsa: the harvest feast: millet sheaves + a granary, bendre drums, the chief's parasol, Burkina flags."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    granary(c + BACK * 1.6 - RIGHT * 1.6, 0.8, 1.6)
    granary(c + BACK * 1.7 + RIGHT * 1.8, 0.7, 1.4)
    for k in range(5):                                                                 # millet sheaves stood up
        s = c + BACK * 1.4 + RIGHT * (-0.8 + k * 0.4)
        cyl((s.x, s.y, 0.55), 0.12, 1.1, M['millet'], r2=0.05, verts=8)
        ball((s.x, s.y, 1.15), (0.14, 0.14, 0.18), M['gold'], sub=1)
    parasol(c - RIGHT * 0.2 + BACK * 0.2, 2.5)
    for k, dx in enumerate((-1.4, -0.8, 0.9, 1.5)):
        bendre(c + RIGHT * dx - BACK * 0.9, 0.3 if k % 2 == 0 else 0.25)
    flagpole(c - RIGHT * 3.0 - BACK * 0.4, name='BfPoleA')
    flagpole(c + RIGHT * 2.7 - BACK * 0.6, name='BfPoleB')

'''


def source():
    """igbo_village.py with the Mossi look and the Mooré places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'moore_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    # the town is in Burkina Faso: the school flies the Burkina flag
    nga = """    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)"""
    bf = """    bf_flag(f.x + 0.47, f.y, 2.85, name='BfSchool')"""
    if nga not in src:
        raise SystemExit('moore_village_src: flag code not found in igbo_village.py')
    src = src.replace(nga, bf, 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
