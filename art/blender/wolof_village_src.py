# The Wolof town (a Dakar neighbourhood, 12/16, notes/wolof-plan.md): the Igbo village script with a Senegalese look,
# shared by the town map (wolof_village.py) and the lesson backdrops (wolof_backdrops.py). Plain Python, no bpy:
# source() returns the patched text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (art/WOLOF_RESEARCH.md): pale Dakar sand, flat-roofed cement houses washed in ochre / cream / pastel,
# some zinc roofs, baobabs + neem trees with a few coconut palms; the seven places:
#   1 Sunu gox      the neighbourhood corner: a big neem tree, benches, the attaaya tea set on a brazier, a car rapide
#   2 Kër Maam      Maam Ndiaye's compound: a cream house behind a wall with a blue metal gate, mats, stools, a sabar drum
#   3 school+stall  the Igbo school with the SENEGAL flag (green / yellow / red, a green star on the yellow)
#   4 Bitig         Baay Samba's boutique: cream walls, a blue-and-green front, a barred hatch of goods, a bench
#   5 Sàndaga       stalls under umbrellas, a line of wax-print cloths, a table of fish
#   6 Waañu Yaay    the courtyard kitchen: three stones with the cin pot, the mortar (gënn), a shared bowl on a mat, a water jar
#   7 Tabaski       the mosque front with a minaret, rams tied for the feast, Senegal flags
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Wolof patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # pale Dakar sand
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#ead6a8', '#dcc38e', '#c9ad78', '#a89a66'], bump=0.22, rough=1.0),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#f2e4c2', '#e6d4ac'], scale=0.6, bump=0.15),"),
    ("'swept': tex_mat('Swept', 'adobe', ['#e6cfa2', '#d6bb88'], scale=0.6, bump=0.12),",
     "'swept': tex_mat('Swept', 'adobe', ['#eedcb2', '#e0c99a'], scale=0.6, bump=0.12),"),
    # ochre-washed cement walls instead of red mud
    ("'adobe': tex_mat('Adobe', 'adobe', ['#d49a62', '#bf8550'], bump=0.2),",
     "'adobe': tex_mat('Adobe', 'adobe', ['#e3b77c', '#d4a468'], bump=0.12),"),
    # flat-roofed cement houses, some zinc
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['adobe', 'plain', 'adobe', 'brick', 'plain']"),
    ("            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='tile')",
     "            adobe_house(p, random.uniform(3.0, 3.6), random.uniform(2.0, 2.3), 2.2)"),
    # baobabs + neem trees, a few coconut palms
    ("            palm(p, random.uniform(0.85, 1.15), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)))",
     "            (baobab if random.random() < 0.5 else palm)(p, random.uniform(0.8, 1.0))"),
    # a groundnut field (sandy ridges) instead of the red yam mounds
    ("'mound': mat('Mound', '#9c4e2b', vary=0.1, scale=3),", "'mound': mat('Mound', '#c9a66e', vary=0.1, scale=3),"),
    # the Wolof pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/wolof/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/wolof/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('wo-gox', (150, 606)"),
    ("('ig-obi', (420, 604)", "('wo-ker', (420, 604)"),
    ("('ig-compound', (700, 600)", "('wo-school', (700, 600)"),
    ("('ig-shop', (760, 430)", "('wo-bitig', (760, 430)"),
    ("('ig-market', (480, 428)", "('wo-sandaga', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('wo-kitchen', (300, 262)"),
    ("('ig-festival', (720, 256)", "('wo-tabaski', (720, 256)"),
]

# Wolof builders, inserted just before the scene is built so PLACES picks them up by name.
PLACES_CODE = r'''
# ── Wolof places (wolof_village_src.py) ─────────────────────────────────────
M['green'] = mat('Green', '#1f8a4c', vary=0.05)
M['yellow'] = mat('Yellow', '#f2c318', vary=0.05)
M['black'] = mat('Black', '#1d1a18', vary=0.03)
M['white'] = mat('WhitePaint', '#efebe2', vary=0.03)
M['shopBlue'] = mat('ShopBlue', '#2f6fb3', vary=0.04)
M['umbR'] = mat('UmbrellaRed', '#c8322c', vary=0.04)
M['umbB'] = mat('UmbrellaBlue', '#2f6fb3', vary=0.04)
M['clay'] = mat('ClayPot', '#8c4a2c', rough=0.7, vary=0.08)
M['reed'] = tex_mat('Reed', 'thatch', ['#d4b678', '#c9a86a', '#a8874e'], scale=2.0, bump=0.3)
M['fish'] = mat('Fish', '#c9ccc8', rough=0.45, vary=0.1)
M['baobab'] = mat('Baobab', '#8f7e6c', vary=0.15, scale=4)
M['wool'] = mat('Wool', '#e8e0d0', rough=1.0, vary=0.1, scale=6)
M['metal'] = mat('Metal', '#3a3d40', rough=0.5, vary=0.05)

def sn_flag(x, y, zc, wd=0.84, ht=0.56, name='Sn'):
    """The Senegal flag facing -y, centre (x, zc): green / yellow / red vertical stripes, a green star on the yellow."""
    sw = wd / 3
    for k, col in enumerate(('#00853f', '#fdef42', '#e31b23')):
        box((x - wd / 2 + sw * (k + 0.5), y, zc), (sw, 0.03, ht), mat(name + 'S' + str(k), col, vary=0.02), bv=0)
    R, r = ht * 0.2, ht * 0.08
    pts = []
    for n in range(10):
        a = math.pi / 2 + n * math.pi / 5
        rr = R if n % 2 == 0 else r
        pts.append((x + rr * math.cos(a), y - 0.025, zc + rr * math.sin(a)))
    mesh_obj(name + 'Star', [(x, y - 0.025, zc)] + pts, [(0, 1 + n, 1 + (n + 1) % 10) for n in range(10)], mat(name + 'Star', '#00853f', vary=0.02), solid=0.003)

def flagpole(p, h=3.2, name='SnPole'):
    cyl((p.x, p.y, h / 2), 0.04, h, M['cream'], verts=8)
    sn_flag(p.x + 0.46, p.y, h - 0.32, 0.84, 0.56, name)

def baobab(p, s=1.0):
    """A fat-trunked baobab (guy) with bare, stubby branches."""
    cyl((p.x, p.y, 1.3 * s), 0.85 * s, 2.6 * s, M['baobab'], r2=0.55 * s, verts=14)
    for k in range(6):
        a = k / 6 * math.tau + random.uniform(-0.3, 0.3)
        q = Vector((p.x + math.cos(a) * 1.6 * s, p.y + math.sin(a) * 1.6 * s, (3.2 + random.uniform(0, 0.6)) * s))
        rod((p.x, p.y, 2.5 * s), q, 0.16 * s, M['baobab'], r2=0.06 * s, verts=6)
        ball((q.x, q.y, q.z + 0.2), (0.45 * s, 0.45 * s, 0.3 * s), M['leaf'], sub=2, lumpy=0.1)

def neem(p, s=1.0):
    """A big shady neem tree (nim), the tree every Dakar corner sits under."""
    cyl((p.x, p.y, 1.1 * s), 0.3 * s, 2.2 * s, M['woodDark'], r2=0.2 * s, verts=10)
    for (dx, dy, dz, r) in [(0, 0, 3.1, 1.6), (1.0, 0.3, 2.8, 1.15), (-1.0, 0.2, 2.9, 1.2), (0.2, -0.9, 2.8, 1.1), (0, 0.7, 3.6, 1.05)]:
        ball((p.x + dx * s, p.y + dy * s, dz * s), (r * s, r * s, r * 0.7 * s), M['leafDark'] if r < 1.12 else M['leaf'], sub=3, lumpy=0.22)

def bench(p, rot=0.0, L=1.6):
    box((p.x, p.y, 0.42), (L, 0.36, 0.06), M['wood'], rot=rot, bv=0.01)
    for t in (-0.4, 0.4):
        q = Vector((p.x + math.cos(rot) * t * L, p.y + math.sin(rot) * t * L, 0))
        box((q.x, q.y, 0.2), (0.06, 0.32, 0.4), M['woodDark'], rot=rot, bv=0)

def mat_on_ground(p, col, rot=0.0):
    box((p.x, p.y, 0.02), (1.0, 0.7, 0.03), col, rot=rot, bv=0)

def attaaya(p):
    """The attaaya tea set: a little charcoal brazier with the teapot, glasses on a tray on a low stool."""
    cyl((p.x, p.y, 0.15), 0.16, 0.3, M['metal'], r2=0.12, verts=12)
    ball((p.x, p.y, 0.33), (0.12, 0.12, 0.05), M['fire'], sub=1)
    cyl((p.x, p.y, 0.45), 0.1, 0.18, M['shopBlue'], r2=0.07, verts=12)
    rod((p.x + 0.08, p.y, 0.48), (p.x + 0.2, p.y, 0.56), 0.015, M['shopBlue'], verts=5)
    t = p + RIGHT * 0.55
    box((t.x, t.y, 0.25), (0.5, 0.4, 0.04), M['wood'], bv=0.01)
    box((t.x, t.y, 0.12), (0.4, 0.3, 0.24), M['woodDark'], bv=0.01)
    for k in range(4):
        cyl((t.x - 0.15 + k * 0.1, t.y, 0.31), 0.03, 0.08, M['glass'], verts=8)

def car_rapide(p, rot=0.0):
    """A car rapide: the old minibus painted blue and yellow, with a ladder and a roof rack."""
    box((p.x, p.y, 0.95), (3.4, 1.6, 1.3), M['shopBlue'], rot=rot, bv=0.15)
    box((p.x, p.y, 1.42), (3.42, 1.62, 0.3), M['yellow'], rot=rot, bv=0.04)
    box((p.x + 1.8, p.y, 0.7), (0.4, 1.5, 0.8), M['shopBlue'], rot=rot, bv=0.12)     # the bonnet
    for k in range(4):                                                                 # windows
        box((p.x - 1.2 + k * 0.7, p.y - 0.81, 1.1), (0.5, 0.03, 0.4), M['glass'], bv=0)
    for dx in (-1.1, 1.3):
        for dy in (-0.78, 0.78):
            cyl((p.x + dx, p.y + dy, 0.32), 0.3, 0.2, M['pot'], rot=(math.pi / 2, 0, 0), verts=14)
    box((p.x - 0.2, p.y, 1.68), (2.6, 1.4, 0.06), M['metal'], bv=0.01)                 # roof rack
    for k in range(3):
        box((p.x - 0.9 + k * 0.6, p.y + 0.1, 1.85), (0.5, 0.5, 0.3), [M['red'], M['cream'], M['gold']][k], bv=0.03)

def gate_wall(c, w=4.6, h=1.7, gw=1.1):
    """A cement compound wall facing -y with a blue metal gate in the middle."""
    for sx in (-1, 1):
        x = c.x + sx * (gw / 2 + (w - gw) / 4)
        box((x, c.y, h / 2), ((w - gw) / 2, 0.22, h), M['cream'], bv=0.03)
    box((c.x, c.y, h * 0.45), (gw, 0.06, h * 0.9), M['shopBlue'], bv=0.01)
    for k in range(5):
        box((c.x - gw / 2 + 0.1 + k * (gw - 0.2) / 4, c.y - 0.04, h * 0.45), (0.03, 0.03, h * 0.86), M['metal'], bv=0)

def sabar(p, hgt=0.75):
    cyl((p.x, p.y, hgt / 2), 0.17, hgt, M['woodDark'], r2=0.11, verts=14)
    cyl((p.x, p.y, hgt + 0.01), 0.18, 0.03, M['skin'], verts=14)
    for k in range(6):                                                                 # the pegs round the top
        a = k * math.tau / 6
        rod((p.x + 0.17 * math.cos(a), p.y + 0.17 * math.sin(a), hgt - 0.25), (p.x + 0.19 * math.cos(a), p.y + 0.19 * math.sin(a), hgt - 0.08), 0.015, M['wood'], verts=4)

def ram(p, rot=0.0):
    """A Tabaski ram: a woolly body, dark legs and face, curled horns."""
    ca, sa = math.cos(rot), math.sin(rot)
    ball((p.x, p.y, 0.55), (0.55 * abs(ca) + 0.3 * abs(sa), 0.55 * abs(sa) + 0.3 * abs(ca), 0.3), M['wool'], sub=2, lumpy=0.12)
    h = Vector((p.x + ca * 0.55, p.y + sa * 0.55, 0.75))
    ball((h.x, h.y, h.z), (0.15, 0.15, 0.17), M['woodDark'], sub=2)
    for side in (-1, 1):
        ball((h.x - sa * 0.13 * side, h.y + ca * 0.13 * side, h.z + 0.08), (0.09, 0.09, 0.09), M['cream'], sub=1)
    for dx in (-0.3, 0.3):
        for dy in (-0.12, 0.12):
            q = Vector((p.x + ca * dx - sa * dy, p.y + sa * dx + ca * dy, 0))
            cyl((q.x, q.y, 0.18), 0.04, 0.36, M['woodDark'], verts=6)

def place_square(c):
    """Sunu gox: the corner under a big neem tree: benches, the attaaya tea set, a car rapide passing."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    neem(c - RIGHT * 1.0 + BACK * 0.9, 1.0)
    bench(c + RIGHT * 0.6 - BACK * 0.8, rot=math.radians(15))
    bench(c - RIGHT * 1.9 - BACK * 0.9, rot=math.radians(-15), L=1.3)
    attaaya(c - RIGHT * 0.4 - BACK * 0.2)
    car_rapide(c + RIGHT * 2.6 + BACK * 1.2)

def place_obi(c):
    """Kër Maam Ndiaye: the cream house behind the compound wall with its blue gate, mats and stools, Mbaye's sabar."""
    adobe_house(c + BACK * 1.4 + RIGHT * 0.4, 3.4, 2.2, 2.3)
    gate_wall(c + BACK * 0.1, 4.8, 1.5, 1.1)
    d = c - BACK * 0.9
    mat_on_ground(d + RIGHT * 0.6, M['reed'], rot=math.radians(10))
    mat_on_ground(d - RIGHT * 0.7, M['reed'], rot=math.radians(-15))
    for k in range(3):
        stool(d + RIGHT * (k - 1) * 1.0 - BACK * 0.7)
    sabar(d + RIGHT * 1.9 + BACK * 0.2)
    sabar(d + RIGHT * 2.25 + BACK * 0.0, 0.6)

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Baay Samba's bitig: cream walls, a blue-and-green painted front, a barred hatch of goods, a bench."""
    w, d, h = 2.8, 2.0, 2.3
    box((c.x, c.y, h / 2), (w, d, h), M['cream'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, 0.45), (w + 0.04, 0.04, 0.9), M['shopBlue'], bv=0)
    box((c.x, c.y - d / 2 - 0.02, h - 0.3), (w + 0.04, 0.04, 0.38), M['green'], bv=0)
    box((c.x, c.y, h + 0.08), (w + 0.2, d + 0.2, 0.12), M['cream'], bv=0.02)
    box((c.x + 0.2, c.y - d / 2 - 0.03, 1.3), (1.6, 0.05, 0.8), M['woodDark'], bv=0)
    for row, z in enumerate((1.1, 1.45)):
        for k in range(5):
            col = [M['red'], M['cream'], M['yellow'], M['green']][(k + row) % 4]
            box((c.x - 0.35 + k * 0.28, c.y - d / 2 - 0.07, z), (0.2, 0.06, 0.24), col, bv=0.01)
    for k in range(6):                                                                 # the bars
        box((c.x - 0.55 + k * 0.3, c.y - d / 2 - 0.11, 1.3), (0.025, 0.025, 0.8), M['black'], bv=0)
    box((c.x + 0.2, c.y - d / 2 - 0.3, 0.9), (1.8, 0.45, 0.08), M['wood'], bv=0.02)
    bench(c - BACK * (d / 2 + 0.95), L=1.6)

def place_market(c):
    """Marse Sàndaga: stalls under umbrellas, a line of wax-print cloths, a table of fish."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['umbR'], 'yam')
    stall(c + RIGHT * 2.3, M['umbB'], 'pepper')
    a = c + BACK * 1.8 - RIGHT * 1.6; b = c + BACK * 1.8 + RIGHT * 1.6
    for p in (a, b):
        cyl((p.x, p.y, 1.0), 0.05, 2.0, M['woodDark'], verts=6)
    rod(tuple(a + Vector((0, 0, 1.9))), tuple(b + Vector((0, 0, 1.9))), 0.02, M['woodDark'], verts=4)
    pals = [(M['blue'], M['yellow']), (M['red'], M['cream']), (M['green'], M['gold']), (M['teal'], M['red']), (M['gold'], M['blue'])]
    for k in range(5):                                                                 # wax prints: a base colour, a border, big motifs
        q = a + (b - a) * ((k + 0.5) / 5)
        base, dot = pals[k]
        box((q.x, q.y, 1.35), (0.52, 0.04, 1.05), base, bv=0)
        box((q.x, q.y - 0.025, 0.9), (0.52, 0.01, 0.1), dot, bv=0)
        for r in range(2):
            ball((q.x, q.y - 0.03, 1.2 + r * 0.42), (0.14, 0.01, 0.14), dot, sub=1)
    f = c - BACK * 1.2                                                                 # the fish table
    box((f.x, f.y, 0.7), (1.8, 0.8, 0.06), M['wood'], bv=0.01)
    for dx in (-0.8, 0.8):
        for dy in (-0.32, 0.32):
            cyl((f.x + dx, f.y + dy, 0.35), 0.04, 0.7, M['woodDark'], verts=6)
    for k in range(10):
        ball((f.x - 0.7 + (k % 5) * 0.35, f.y - 0.18 + (k // 5) * 0.36, 0.76), (0.15, 0.06, 0.03), M['fish'], sub=1)

def place_kitchen(c):
    """Waañu Yaay: the courtyard kitchen: three stones with the cin pot, the mortar, a shared bowl on a mat, a water jar."""
    adobe_house(c + BACK * 1.2 - RIGHT * 0.6, 3.0, 2.0, 2.1)
    f = c - BACK * 0.6 + RIGHT * 0.8                                                   # three stones + the cin
    for k in range(3):
        a = k * math.tau / 3
        ball((f.x + 0.3 * math.cos(a), f.y + 0.3 * math.sin(a), 0.14), (0.16, 0.16, 0.14), M['stone'], sub=2)
    ball((f.x, f.y, 0.08), (0.2, 0.2, 0.05), M['fire'], sub=1)
    cyl((f.x, f.y, 0.48), 0.36, 0.42, M['metal'], r2=0.3, verts=18)
    w = c - RIGHT * 1.9 - BACK * 0.6                                                   # the mortar + pestle
    cyl((w.x, w.y, 0.3), 0.3, 0.6, M['wood'], r2=0.24, verts=16)
    cyl((w.x, w.y, 0.61), 0.28, 0.03, M['woodDark'], verts=16)
    rod((w.x - 0.05, w.y, 0.6), (w.x + 0.25, w.y + 0.1, 1.9), 0.05, M['wood'], verts=8)
    m2 = c + RIGHT * 2.1 - BACK * 0.3                                                  # the shared bowl on a mat
    mat_on_ground(m2, M['reed'], rot=math.radians(8))
    cyl((m2.x, m2.y, 0.1), 0.42, 0.14, M['cream'], r2=0.3, verts=20)
    ball((m2.x, m2.y, 0.17), (0.36, 0.36, 0.06), M['gold'], sub=2)
    j = c - RIGHT * 0.3 + BACK * 0.1                                                   # the clay water jar
    ball((j.x, j.y, 0.35), (0.3, 0.3, 0.35), M['clay'], sub=3)
    cyl((j.x, j.y, 0.7), 0.12, 0.08, M['clay'], verts=12)

def place_festival(c):
    """Tabaski: the mosque front with a minaret and green door, rams tied for the feast, Senegal flags."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    s = c + BACK * 1.4
    box((s.x, s.y, 1.2), (3.6, 1.6, 2.4), M['white'], bv=0.05)                       # the mosque
    box((s.x, s.y - 0.81, 0.85), (0.9, 0.04, 1.6), M['green'], bv=0.02)
    ball((s.x, s.y - 0.81, 1.65), (0.45, 0.04, 0.3), M['green'], sub=1)
    for dx in (-1.2, 1.2):
        box((s.x + dx, s.y - 0.81, 1.4), (0.4, 0.04, 0.6), M['green'], bv=0.01)
    m = s + RIGHT * 2.1
    box((m.x, m.y, 2.0), (0.8, 0.8, 4.0), M['white'], bv=0.04)                         # the minaret
    box((m.x, m.y, 4.1), (1.0, 1.0, 0.2), M['green'], bv=0.02)
    ball((m.x, m.y, 4.45), (0.4, 0.4, 0.45), M['green'], sub=2)
    ball((s.x, s.y, 2.6), (0.9, 0.7, 0.55), M['green'], sub=2)                         # the dome
    for k, (dx, dy, r) in enumerate([(-1.6, -1.2, 0.3), (-0.5, -1.5, -0.4), (0.8, -1.3, 2.8)]):
        q = c + RIGHT * dx + BACK * dy
        ram(q, r)
        rod((q.x, q.y, 0.05), (q.x + 0.5, q.y - 0.3, 0.6), 0.015, M['woodDark'], verts=4)   # the tether
        cyl((q.x + 0.5, q.y - 0.3, 0.35), 0.04, 0.7, M['woodDark'], verts=6)
    flagpole(c - RIGHT * 2.8 + BACK * 0.2, name='SnPoleA')
    flagpole(c + RIGHT * 2.4 - BACK * 0.9, name='SnPoleB')

'''


def source():
    """igbo_village.py with the Dakar look and the Wolof places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'wolof_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    # the town is in Senegal: the school flies the Senegal flag
    nga = """    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)"""
    sn = """    sn_flag(f.x + 0.47, f.y, 2.85, name='SnSchool')"""
    if nga not in src:
        raise SystemExit('wolof_village_src: flag code not found in igbo_village.py')
    src = src.replace(nga, sn, 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
