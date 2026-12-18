# The Amharic town (an Ethiopian highland town, Gondar / Bahir Dar country, 12/18, notes/amharic-plan.md): the Igbo
# village script with a highland look, shared by the town map (amharic_village.py) and the lesson backdrops
# (amharic_backdrops.py). Plain Python, no bpy: source() returns the patched text of igbo_village.py.
#
# What changes: green-brown highland earth with red-brown paths, round tukuls with conical thatch + chika (straw-mud)
# houses with zinc roofs, eucalyptus trees + a big warka (sycamore fig) instead of palms; the seven places:
#   1 Adebabay       the town square under a warka tree: benches, a buna stand (jebena + little cups), a blue bajaj
#   2 Gash Tesfaye   his compound: a chika wall with a blue metal gate, a tukul + a zinc-roof house, the coffee ceremony
#                    (rekebot table, jebena, cups on fresh grass), Yonas's kebero
#   3 school+stall   the Igbo school with the ETHIOPIAN flag (green, yellow, red, the blue disc with a yellow star)
#   4 Weyzero Almaz  her suk: a sky-blue kiosk with a zinc roof, shelves of goods, a bench
#   5 Merkato        stalls under umbrellas, a line of white netela cloth with tibeb borders, baskets of teff + berbere
#   6 Emama's madbet a tukul kitchen: three stones + the mitad griddle, a jebena, a mesob basket table, a water jar
#   7 Meskel         the Demera: a tall cone of poles topped by a cross, yellow adey abeba flowers, kebero, flags
# A patch = (old, new); every old text must be found, or the run stops.
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # green-brown highland earth, red-brown paths
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#9a9a5e', '#8a8c52', '#a08a5c', '#6e7c44'], bump=0.25, rough=1.0),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#c09070', '#b08262'], scale=0.6, bump=0.15),"),
    ("'swept': tex_mat('Swept', 'adobe', ['#e6cfa2', '#d6bb88'], scale=0.6, bump=0.12),",
     "'swept': tex_mat('Swept', 'adobe', ['#c8a080', '#b89070'], scale=0.6, bump=0.12),"),
    # chika (straw-mud) walls, grey-brown
    ("'adobe': tex_mat('Adobe', 'adobe', ['#d49a62', '#bf8550'], bump=0.2),",
     "'adobe': tex_mat('Adobe', 'adobe', ['#a88a6a', '#98785a'], bump=0.22),"),
    # tukuls + chika houses with zinc, no brick
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['round', 'adobe', 'round', 'shack', 'plain']"),
    ("            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='tile')",
     "            round_hut(p, random.uniform(1.2, 1.4), 1.7)"),
    # eucalyptus + warka instead of palms
    ("            palm(p, random.uniform(0.85, 1.15), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)))",
     "            (warka if random.random() < 0.2 else eucalyptus)(p, random.uniform(0.85, 1.05))"),
    # a teff field instead of the yam mounds
    ("'mound': mat('Mound', '#9c4e2b', vary=0.1, scale=3),", "'mound': mat('Mound', '#b8a458', vary=0.1, scale=3),"),
    # the school compound wall in chika
    ("box((p.x, p.y, h / 2), (sx, sy, h), mat('CompoundWall', '#c27a4b'), bv=0.04)",
     "box((p.x, p.y, h / 2), (sx, sy, h), mat('CompoundWall', '#a88a6a'), bv=0.04)"),
    # no plantains in the highlands: eucalyptus instead (defined with the places, called after them)
    ("def plantain(p, s=1.0):\n", "def plantain(p, s=1.0):\n    return eucalyptus(p, 0.75 * s)\n"),
    # a teff field: low golden tufts, no yam stakes
    ("            rod((p.x, p.y, 0.2), (p.x + 0.05, p.y, 1.1), 0.025, M['wood'], verts=4)\n            ball((p.x + 0.05, p.y, 0.95), (0.16, 0.16, 0.2), M['leaf'], sub=1)\n",
     "            cyl((p.x, p.y, 0.35), 0.3, 0.5, M['mound'], r2=0.05, verts=8)\n"),
    # the Amharic pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/amharic/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/amharic/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('am-adebabay', (150, 606)"),
    ("('ig-obi', (420, 604)", "('am-gash', (420, 604)"),
    ("('ig-compound', (700, 600)", "('am-school', (700, 600)"),
    ("('ig-shop', (760, 430)", "('am-suk', (760, 430)"),
    ("('ig-market', (480, 428)", "('am-merkato', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('am-madbet', (300, 262)"),
    ("('ig-festival', (720, 256)", "('am-meskel', (720, 256)"),
]

PLACES_CODE = r'''
# ── Amharic places (amharic_village_src.py) ─────────────────────────────────
M['etGreen'] = mat('EtGreen', '#1f8a3a', vary=0.03)
M['yellow'] = mat('Yellow', '#f2c21e', vary=0.05)
M['etRed'] = mat('EtRed', '#d8262a', vary=0.03)
M['sky'] = mat('SkyBlue', '#4a8ac0', vary=0.03)
M['umbG'] = mat('UmbrellaGreen', '#2f8a4c', vary=0.04)
M['umbY'] = mat('UmbrellaYellow', '#e8b828', vary=0.04)
M['clay'] = mat('ClayPot', '#5a3a2a', rough=0.6, vary=0.08)
M['teff'] = mat('Teff', '#c8a878', rough=0.8, vary=0.1, scale=4)
M['berbere'] = mat('Berbere', '#b8321e', rough=0.8, vary=0.08)
M['grass'] = mat('FreshGrass', '#6a9a3a', rough=0.9, vary=0.1, scale=4)
M['euBark'] = mat('EucalyptusBark', '#c8c0b0', vary=0.1, scale=4)
M['euLeaf'] = mat('EucalyptusLeaf', '#6a8a6a', vary=0.12, scale=3)
M['figBark'] = mat('WarkaBark', '#7a6a58', vary=0.12, scale=4)
M['metal'] = mat('Metal', '#3a3d40', rough=0.5, vary=0.05)
M['white'] = mat('Netela', '#f4f1e8', rough=0.9, vary=0.02)
M['basket'] = tex_mat('Basket', 'thatch', ['#d4b678', '#c9a86a', '#a8874e'], scale=2.0, bump=0.3)
M['chika'] = tex_mat('Chika', 'adobe', ['#a88a6a', '#98785a'], bump=0.22)
M['pole'] = mat('DemeraPole', '#b89a6a', vary=0.12, scale=4)

def et_flag(x, y, zc, wd=0.84, ht=0.56, name='Et'):
    """The Ethiopian flag facing -y, centre (x, zc): green, yellow, red bands; a blue disc with a yellow star."""
    for k, col in enumerate(('#1f8a3a', '#f2c21e', '#d8262a')):
        box((x, y, zc + ht / 3 - k * ht / 3), (wd, 0.03, ht / 3), mat(name + str(k), col, vary=0.02), bv=0)
    cyl((x, y - 0.02, zc), ht * 0.24, 0.01, mat(name + 'Disc', '#1f3a9a', vary=0.0), verts=20, rot=(math.radians(90), 0, 0))
    R, r = ht * 0.17, ht * 0.07
    pts = []
    for n in range(10):
        a = math.pi / 2 + n * math.pi / 5
        rr = R if n % 2 == 0 else r
        pts.append((x + rr * math.cos(a), y - 0.03, zc + rr * math.sin(a)))
    mesh_obj(name + 'Star', [(x, y - 0.03, zc)] + pts, [(0, 1 + n, 1 + (n + 1) % 10) for n in range(10)], mat(name + 'Star', '#f2c21e', vary=0.0), solid=0.003)

def flagpole(p, h=3.2, name='EtPole'):
    cyl((p.x, p.y, h / 2), 0.04, h, M['cream'], verts=8)
    et_flag(p.x + 0.46, p.y, h - 0.32, 0.84, 0.56, name)

def eucalyptus(p, s=1.0):
    """A eucalyptus (bahir zaf): a tall pale trunk and a narrow grey-green crown."""
    cyl((p.x, p.y, 1.9 * s), 0.12 * s, 3.8 * s, M['euBark'], r2=0.07 * s, verts=8)
    for (dz, r) in [(3.0, 0.7), (3.7, 0.6), (4.3, 0.45)]:
        ball((p.x + random.uniform(-0.15, 0.15), p.y + random.uniform(-0.15, 0.15), dz * s), (r * s, r * s, r * 1.2 * s), M['euLeaf'], sub=2, lumpy=0.25)

def warka(p, s=1.0):
    """A warka (sycamore fig): a thick short trunk and a very wide flat crown, the meeting tree."""
    cyl((p.x, p.y, 0.9 * s), 0.45 * s, 1.8 * s, M['figBark'], r2=0.32 * s, verts=12)
    for (dx, dy, dz, r) in [(0, 0, 2.5, 1.7), (1.2, 0.4, 2.3, 1.1), (-1.2, -0.3, 2.3, 1.15), (0.2, -1.0, 2.5, 1.0), (-0.3, 1.0, 2.4, 1.0)]:
        ball((p.x + dx * s, p.y + dy * s, dz * s), (r * s, r * s, r * 0.55 * s), M['leafDark'] if r < 1.2 else M['leaf'], sub=3, lumpy=0.22)

def bench(p, rot=0.0, L=1.6):
    box((p.x, p.y, 0.42), (L, 0.36, 0.06), M['wood'], rot=rot, bv=0.01)
    for t in (-0.4, 0.4):
        q = Vector((p.x + math.cos(rot) * t * L, p.y + math.sin(rot) * t * L, 0))
        box((q.x, q.y, 0.2), (0.06, 0.32, 0.4), M['woodDark'], rot=rot, bv=0)

def bajaj(p, rot=0.0):
    """A bajaj: a blue three-wheeler with a canvas roof."""
    ca, sa = math.cos(rot), math.sin(rot)
    def at(dx, dy, z): return (p.x + ca * dx - sa * dy, p.y + sa * dx + ca * dy, z)
    for (dx, dy) in ((0.55, 0), (-0.45, -0.4), (-0.45, 0.4)):
        cyl(at(dx, dy, 0.22), 0.22, 0.1, M['metal'], verts=14, rot=(math.radians(90), 0, rot))
    box(at(0, 0, 0.6), (1.4, 0.95, 0.5), M['sky'], rot=rot, bv=0.08)
    box(at(-0.1, 0, 1.35), (1.3, 1.0, 0.06), mat('BajajRoof', '#2a2a30', vary=0.03), rot=rot, bv=0.03)
    for (dx, dy) in ((0.55, 0.45), (0.55, -0.45), (-0.7, 0.45), (-0.7, -0.45)):
        cyl(at(dx, dy, 1.0), 0.03, 0.7, M['metal'], verts=6)

def jebena(p, z=0.0, s=1.0):
    """The jebena: a round black clay coffee pot with a long neck and a spout."""
    ball((p.x, p.y, z + 0.13 * s), (0.13 * s, 0.13 * s, 0.13 * s), M['clay'], sub=2)
    cyl((p.x, p.y, z + 0.3 * s), 0.035 * s, 0.22 * s, M['clay'], verts=10)
    rod((p.x + 0.08 * s, p.y, z + 0.16 * s), (p.x + 0.2 * s, p.y, z + 0.28 * s), 0.02 * s, M['clay'], verts=6)

def buna(p, rot=0.0):
    """The coffee set: a low rekebot table with little white cups, the jebena beside it on fresh grass."""
    cyl((p.x, p.y, 0.015), 0.9, 0.02, M['grass'], verts=20)
    box((p.x, p.y, 0.3), (0.7, 0.45, 0.05), M['woodDark'], rot=rot, bv=0.01)
    box((p.x, p.y, 0.14), (0.62, 0.38, 0.26), M['wood'], rot=rot, bv=0.01)
    for k in range(6):
        cyl((p.x - 0.22 + (k % 3) * 0.22, p.y - 0.08 + (k // 3) * 0.16, 0.36), 0.035, 0.06, M['cream'], verts=10)
    jebena(p + RIGHT * 0.6, 0.0)

def kebero(p, s=1.0):
    """The kebero drum standing on its wide end."""
    cyl((p.x, p.y, 0.32 * s), 0.24 * s, 0.64 * s, mat('Kebero', '#8a4a22', vary=0.05), r2=0.17 * s, verts=16)
    cyl((p.x, p.y, 0.645 * s), 0.17 * s, 0.02, M['skin'], verts=16)

def gate_wall(c, w, d, h=1.6):
    """A chika compound wall with a blue metal gate at the front."""
    box((c.x, c.y + d / 2, h / 2), (w, 0.2, h), M['chika'], bv=0.05)
    gap = 1.4
    for sgn in (-1, 1):
        box((c.x + sgn * w / 2, c.y, h / 2), (0.2, d, h), M['chika'], bv=0.05)
        seg = (w - gap) / 2
        box((c.x + sgn * (gap / 2 + seg / 2), c.y - d / 2, h / 2), (seg, 0.2, h), M['chika'], bv=0.05)
    for sgn in (-1, 1):                                                                # the two blue gate leaves, opened outward
        box((c.x + sgn * (gap / 2 + 0.05), c.y - d / 2 - 0.35, h * 0.55), (0.05, 0.7, h * 1.05), M['sky'], bv=0.01)

def zinc_house(c, w=3.0, d=2.0, h=2.1):
    """A chika house with a sloped zinc roof and a blue door."""
    box((c.x, c.y, h / 2), (w, d, h), M['chika'], bv=0.05)
    box((c.x, c.y, h + 0.15), (w + 0.4, d + 0.4, 0.08), M['zinc'], rot=0.0, bv=0.01)
    box((c.x, c.y - d / 2 - 0.02, 0.85), (0.8, 0.04, 1.7), M['sky'], bv=0)

def place_square(c):
    """Adebabay: the town square under a warka tree: benches, a buna stand, a blue bajaj."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    warka(c - RIGHT * 1.2 + BACK * 1.0, 0.8)
    bench(c + RIGHT * 0.6 - BACK * 0.8, rot=math.radians(15))
    bench(c - RIGHT * 1.9 - BACK * 0.9, rot=math.radians(-15), L=1.3)
    buna(c - RIGHT * 0.3 - BACK * 0.1)
    bajaj(c + RIGHT * 2.2 + BACK * 0.7, rot=math.radians(20))

def place_obi(c):
    """Gash Tesfaye's compound: a chika wall with a blue gate, a tukul + a zinc house, the coffee ceremony, a kebero."""
    gate_wall(c + BACK * 0.6, 6.4, 3.8, 1.3)
    zinc_house(c + BACK * 1.6 + RIGHT * 0.9, 3.0, 1.6, 2.1)
    round_hut(c - RIGHT * 2.0 + BACK * 1.4, 1.05, 1.6)
    buna(c - RIGHT * 0.5 - BACK * 0.1)
    for k in range(3):
        stool(c + RIGHT * (k - 1) * 0.9 - BACK * 1.0)
    kebero(c + RIGHT * 2.0 - BACK * 0.5)

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Weyzero Almaz's suk: a sky-blue kiosk with a zinc roof, shelves of goods, a bench."""
    w, d, h = 2.8, 2.0, 2.3
    box((c.x, c.y, h / 2), (w, d, h), M['sky'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, 0.4), (w + 0.04, 0.04, 0.8), M['cream'], bv=0)
    box((c.x, c.y - d / 2 - 0.02, h - 0.2), (w + 0.04, 0.04, 0.3), M['yellow'], bv=0)
    box((c.x, c.y, h + 0.08), (w + 0.3, d + 0.4, 0.1), M['zinc'], bv=0.01)
    box((c.x + 0.2, c.y - d / 2 - 0.03, 1.35), (1.6, 0.05, 0.8), M['woodDark'], bv=0)
    for row, z in enumerate((1.15, 1.5)):
        for k in range(5):
            col = [M['etRed'], M['cream'], M['yellow'], M['etGreen']][(k + row) % 4]
            box((c.x - 0.35 + k * 0.28, c.y - d / 2 - 0.07, z), (0.2, 0.06, 0.24), col, bv=0.01)
    box((c.x + 0.2, c.y - d / 2 - 0.3, 0.9), (1.8, 0.45, 0.08), M['wood'], bv=0.02)
    bench(c - BACK * (d / 2 + 0.95), L=1.6)

def place_market(c):
    """Merkato: stalls under umbrellas, a line of white netela cloth with tibeb borders, baskets of teff + berbere."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['umbG'], 'yam')
    stall(c + RIGHT * 2.3, M['umbY'], 'pepper')
    a = c + BACK * 1.8 - RIGHT * 1.6; b = c + BACK * 1.8 + RIGHT * 1.6
    for p in (a, b):
        cyl((p.x, p.y, 1.0), 0.05, 2.0, M['woodDark'], verts=6)
    rod(tuple(a + Vector((0, 0, 1.9))), tuple(b + Vector((0, 0, 1.9))), 0.02, M['woodDark'], verts=4)
    for k in range(5):                                                                 # white cotton with a tibeb border
        q = a + (b - a) * ((k + 0.5) / 5)
        box((q.x, q.y, 1.4), (0.5, 0.04, 0.95), M['white'], bv=0)
        for j, col in enumerate((M['etGreen'], M['yellow'], M['etRed'])):
            box((q.x, q.y - 0.025, 0.98 + j * 0.05), (0.5, 0.02, 0.05), col, bv=0)
    for k in range(4):                                                                 # baskets of teff and berbere
        g = c - BACK * 1.2 + RIGHT * (-1.2 + k * 0.8)
        cyl((g.x, g.y, 0.18), 0.32, 0.36, M['basket'], r2=0.26, verts=16)
        ball((g.x, g.y, 0.38), (0.28, 0.28, 0.12), M['teff'] if k % 2 == 0 else M['berbere'], sub=2)

def place_kitchen(c):
    """Emama's madbet: a tukul kitchen, three stones + the mitad griddle, a jebena, a mesob basket table, a water jar."""
    round_hut(c + BACK * 1.3 - RIGHT * 0.8, 1.15, 1.6)
    f = c - BACK * 0.6 + RIGHT * 0.6                                                   # three stones, the fire, the mitad
    for k in range(3):
        a = k * math.tau / 3
        ball((f.x + 0.32 * math.cos(a), f.y + 0.32 * math.sin(a), 0.12), (0.14, 0.14, 0.13), M['stone'], sub=2)
    ball((f.x, f.y, 0.08), (0.18, 0.18, 0.05), M['fire'], sub=1)
    cyl((f.x, f.y, 0.28), 0.5, 0.04, M['clay'], verts=24)                              # the wide flat mitad
    cyl((f.x, f.y, 0.36), 0.48, 0.12, M['basket'], r2=0.1, verts=20)                   # its woven lid
    jebena(f + RIGHT * 0.9 - BACK * 0.2)
    m = c - RIGHT * 1.9 - BACK * 0.5                                                   # the mesob: a woven basket table with a lid
    cyl((m.x, m.y, 0.25), 0.22, 0.5, M['basket'], r2=0.3, verts=16)
    cyl((m.x, m.y, 0.6), 0.36, 0.2, mat('MesobLid', '#c84a3a', vary=0.08), r2=0.06, verts=16)
    j = c - RIGHT * 0.5 + BACK * 0.1                                                   # the clay water jar (insera)
    ball((j.x, j.y, 0.35), (0.3, 0.3, 0.35), mat('Insera', '#8c4a2c', vary=0.08), sub=3)
    cyl((j.x, j.y, 0.7), 0.12, 0.08, mat('InseraNeck', '#8c4a2c', vary=0.08), verts=12)
    eucalyptus(c + RIGHT * 2.2 + BACK * 1.2, 0.8)

def place_festival(c):
    """Meskel: the Demera, a tall cone of poles topped by a cross; yellow adey abeba flowers, kebero drums, flags."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    d = c + BACK * 0.9
    for k in range(14):                                                                # the poles, leaning in to a point
        a = k * math.tau / 14
        rod((d.x + 0.9 * math.cos(a), d.y + 0.9 * math.sin(a), 0.0), (d.x + 0.08 * math.cos(a), d.y + 0.08 * math.sin(a), 3.4), 0.05, M['pole'], verts=6)
    for k in range(10):                                                                # adey abeba tied round it
        a = k * math.tau / 10
        ball((d.x + 0.55 * math.cos(a), d.y + 0.55 * math.sin(a), 1.4 + (k % 3) * 0.3), (0.1, 0.1, 0.08), M['yellow'], sub=1)
    cyl((d.x, d.y, 3.8), 0.03, 0.8, M['gold'], verts=6)                                # the cross on top
    box((d.x, d.y, 3.95), (0.4, 0.04, 0.05), M['gold'], bv=0)
    for k in range(12):                                                                # flowers on the ground round the square
        a = k * math.tau / 12
        q = c + Vector((math.cos(a) * 3.2, math.sin(a) * 3.2, 0))
        ball((q.x, q.y, 0.12), (0.16, 0.16, 0.1), M['yellow'], sub=1)
    for dx in (-1.6, 1.7):
        kebero(c + RIGHT * dx - BACK * 1.0)
    flagpole(c - RIGHT * 3.0 - BACK * 0.4, name='EtPoleA')
    flagpole(c + RIGHT * 2.7 - BACK * 0.6, name='EtPoleB')

'''


def source():
    """igbo_village.py with the highland look and the Amharic places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'amharic_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    # the town is in Ethiopia: the school flies the Ethiopian flag
    nga = """    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)"""
    bf = """    et_flag(f.x + 0.47, f.y, 2.85, name='EtSchool')"""
    if nga not in src:
        raise SystemExit('amharic_village_src: flag code not found in igbo_village.py')
    src = src.replace(nga, bf, 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
