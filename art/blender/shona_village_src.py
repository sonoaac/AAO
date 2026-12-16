# The Shona village near Masvingo (12/14, notes/shona-plan.md): the Igbo village script with a Zimbabwean look, shared by
# the town map (shona_village.py) and the lesson backdrops (shona_backdrops.py). Plain Python, no bpy: source() returns the
# patched text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (art/SHONA_RESEARCH.md): red-brown earth with dry grass, granite kopjes (smooth grey boulders), msasa trees,
# round huts with thatch mixed with brick houses under zinc roofs; the seven places:
#   1 Mumusha       the village square: a big tree, balancing granite rocks, log benches
#   2 Dare          Sekuru Shumba's dare: his round hut, a ring of stones and stools around a small fire
#   3 school+stall  the Igbo school with the ZIMBABWE flag (7 stripes, white triangle edged black, red star, yellow bird)
#   4 Chitoro       Mai Moyo's brick shop with a green-and-white front, a barred hatch of goods and a bench
#   5 Musika        stalls under umbrellas and a line of bright zambia cloths
#   6 Kitchen hut   Amai's round kitchen hut, three stones with the hari pot, the duri mortar, the dura granary on stilts
#   7 Rusununguko   the festival ground: Zimbabwe flags, tall ngoma drums, an mbira player's bench, benches for guests
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Shona patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # red-brown Masvingo earth with dry grass, ochre mud walls
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#c9a274', '#b0805a', '#9c6c48', '#8f8a52'], bump=0.25, rough=1.0),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#dcc09a', '#ccaa80'], scale=0.6, bump=0.15),"),
    ("'swept': tex_mat('Swept', 'adobe', ['#e6cfa2', '#d6bb88'], scale=0.6, bump=0.12),",
     "'swept': tex_mat('Swept', 'adobe', ['#e2c6a0', '#d2b08a'], scale=0.6, bump=0.12),"),
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['round', 'brick', 'round', 'plain', 'round']"),
    ("            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='tile')",
     "            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='zinc')"),
    # the Shona pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/shona/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/shona/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('sn-musha', (150, 606)"),
    ("('ig-obi', (420, 604)", "('sn-dare', (420, 604)"),
    ("('ig-compound', (700, 600)", "('sn-school', (700, 600)"),
    ("('ig-shop', (760, 430)", "('sn-chitoro', (760, 430)"),
    ("('ig-market', (480, 428)", "('sn-musika', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('sn-kitchen', (300, 262)"),
    ("('ig-festival', (720, 256)", "('sn-festival', (720, 256)"),
]

# Shona builders, inserted just before the scene is built so PLACES picks them up by name.
PLACES_CODE = r'''
# ── Shona places (shona_village_src.py) ─────────────────────────────────────
M['granite'] = tex_mat('Granite', 'adobe', ['#9a948a', '#837d74'], scale=2.0, bump=0.35)
M['green'] = mat('Green', '#2e8b3e', vary=0.05)
M['yellow'] = mat('Yellow', '#f2c318', vary=0.05)
M['black'] = mat('Black', '#1d1a18', vary=0.03)
M['white'] = mat('WhitePaint', '#ece8de', vary=0.03)
M['umbG'] = mat('UmbrellaGreen', '#2e8b3e', vary=0.04)
M['umbY'] = mat('UmbrellaYellow', '#e3b21f', vary=0.04)
M['clay'] = mat('ClayPot', '#8c4a2c', rough=0.7, vary=0.08)

def zw_flag(x, y, zc, wd=0.84, ht=0.5, name='Zw'):
    """The Zimbabwe flag facing -y, centre (x, zc): seven stripes green-yellow-red-black-red-yellow-green, a white
    triangle at the hoist edged in black, a red star with the yellow Zimbabwe bird on it."""
    cols = ['#2e8b3e', '#f2c318', '#d62b2b', '#1d1a18', '#d62b2b', '#f2c318', '#2e8b3e']
    sh = ht / 7
    for k, col in enumerate(cols):
        box((x, y, zc + ht / 2 - sh * (k + 0.5)), (wd, 0.03, sh), mat(name + 'S' + str(k), col, vary=0.02), bv=0)
    x0, top, bot = x - wd / 2, zc + ht / 2, zc - ht / 2
    tip = x0 + ht * 0.62
    mesh_obj(name + 'Edge', [(x0, y - 0.02, top), (tip + 0.03, y - 0.02, zc), (x0, y - 0.02, bot)], [(0, 1, 2)], mat(name + 'Edge', '#1d1a18', vary=0.02), solid=0.003)
    mesh_obj(name + 'Tri', [(x0, y - 0.025, top - 0.035), (tip - 0.02, y - 0.025, zc), (x0, y - 0.025, bot + 0.035)], [(0, 1, 2)],
             mat(name + 'Tri', '#f4f1e8', vary=0.02), solid=0.003)
    sx, sz, R, r = x0 + ht * 0.2, zc, ht * 0.13, ht * 0.055
    pts = []
    for n in range(10):
        a = math.pi / 2 + n * math.pi / 5
        rad = R if n % 2 == 0 else r
        pts.append((sx + rad * math.cos(a), y - 0.03, sz + rad * math.sin(a)))
    mesh_obj(name + 'Star', [(sx, y - 0.03, sz)] + pts, [(0, 1 + n, 1 + (n + 1) % 10) for n in range(10)], mat(name + 'Star', '#d62b2b', vary=0.02), solid=0.004)
    box((sx, y - 0.035, sz + 0.005), (ht * 0.08, 0.01, ht * 0.12), mat(name + 'Bird', '#f2c318', vary=0.02), bv=0)

def flagpole(p, h=3.2, name='ZwPole'):
    cyl((p.x, p.y, h / 2), 0.04, h, M['cream'], verts=8)
    zw_flag(p.x + 0.46, p.y, h - 0.3, 0.84, 0.5, name)

def kopje(p, s=1.0, n=3):
    """Granite kopje: smooth grey boulders, the top one balancing (Matobo / Great Zimbabwe country)."""
    ball((p.x, p.y, 0.55 * s), (1.2 * s, 1.0 * s, 0.7 * s), M['granite'], sub=3, lumpy=0.12 * s)
    if n > 1:
        ball((p.x + 0.9 * s, p.y + 0.3 * s, 0.4 * s), (0.7 * s, 0.6 * s, 0.45 * s), M['granite'], sub=3, lumpy=0.1 * s)
    if n > 2:
        ball((p.x - 0.1 * s, p.y + 0.05 * s, 1.55 * s), (0.6 * s, 0.55 * s, 0.45 * s), M['granite'], sub=3, lumpy=0.08 * s)

def log_bench(p, rot=0.0, L=1.6):
    box((p.x, p.y, 0.24), (L, 0.32, 0.3), M['wood'], rot=rot, bv=0.12)

def place_square(c):
    """Mumusha: the village square under a big tree, a balancing-rock kopje, log benches."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    big_tree(c - RIGHT * 0.9 + BACK * 0.4)
    kopje(c + RIGHT * 2.2 + BACK * 1.2, 0.9)
    log_bench(c + RIGHT * 1.0 - BACK * 0.9, rot=math.radians(20))
    log_bench(c - RIGHT * 1.8 - BACK * 1.0, rot=math.radians(-15), L=1.3)

def place_obi(c):
    """Padare paSekuru: his round hut, and the dare: a ring of stones and stools around a small fire."""
    round_hut(c + BACK * 1.0 + RIGHT * 0.8, 1.4, 1.8)
    d = c - BACK * 0.6 - RIGHT * 0.9
    cyl((d.x, d.y, 0.015), 1.6, 0.03, M['swept'], verts=32)
    for k in range(3):                                                                 # the fire: three stones + embers
        a = k * math.tau / 3
        ball((d.x + 0.22 * math.cos(a), d.y + 0.22 * math.sin(a), 0.1), (0.13, 0.13, 0.1), M['stone'], sub=2)
    ball((d.x, d.y, 0.06), (0.16, 0.16, 0.04), M['fire'], sub=1)
    for k in range(6):                                                                 # stones + stools in a ring
        a = k * math.tau / 6 + 0.3
        q = d + Vector((1.15 * math.cos(a), 1.15 * math.sin(a), 0))
        if k % 2:
            stool(q)
        else:
            ball((q.x, q.y, 0.18), (0.28, 0.24, 0.2), M['granite'], sub=2, lumpy=0.05)

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Mai Moyo's chitoro: brick walls, a green-and-white painted front, a barred hatch full of goods, a bench."""
    w, d, h = 2.8, 2.0, 2.3
    box((c.x, c.y, h / 2), (w, d, h), M['brick'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, 0.45), (w + 0.04, 0.04, 0.9), M['green'], bv=0)
    box((c.x, c.y - d / 2 - 0.02, h - 0.3), (w + 0.04, 0.04, 0.38), M['white'], bv=0)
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
    """Musika mukuru: stalls under umbrellas and a line of bright zambia cloths."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['umbG'], 'yam')
    stall(c + RIGHT * 2.3, M['umbY'], 'pepper')
    a = c + BACK * 1.8 - RIGHT * 1.6; b = c + BACK * 1.8 + RIGHT * 1.6
    for p in (a, b):
        cyl((p.x, p.y, 1.0), 0.05, 2.0, M['woodDark'], verts=6)
    rod(tuple(a + Vector((0, 0, 1.9))), tuple(b + Vector((0, 0, 1.9))), 0.02, M['woodDark'], verts=4)
    pals = [(M['red'], M['yellow']), (M['blue'], M['cream']), (M['green'], M['yellow']), (M['gold'], M['red']), (M['teal'], M['cream'])]
    for k in range(5):                                                                 # zambia: a base colour, a border, big motifs
        q = a + (b - a) * ((k + 0.5) / 5)
        base, dot = pals[k]
        box((q.x, q.y, 1.35), (0.52, 0.04, 1.05), base, bv=0)
        box((q.x, q.y - 0.025, 0.9), (0.52, 0.01, 0.1), dot, bv=0)
        for r in range(2):
            ball((q.x, q.y - 0.03, 1.2 + r * 0.42), (0.14, 0.01, 0.14), dot, sub=1)

def place_kitchen(c):
    """Amai's kitchen hut: the round imba yekubikira, three stones with the hari pot, the duri mortar, the dura granary."""
    round_hut(c + BACK * 1.0 - RIGHT * 0.8, 1.35, 1.7)
    f = c - BACK * 0.6 + RIGHT * 0.8                                                   # three stones + the clay pot
    for k in range(3):
        a = k * math.tau / 3
        ball((f.x + 0.3 * math.cos(a), f.y + 0.3 * math.sin(a), 0.14), (0.16, 0.16, 0.14), M['stone'], sub=2)
    ball((f.x, f.y, 0.08), (0.2, 0.2, 0.05), M['fire'], sub=1)
    ball((f.x, f.y, 0.5), (0.36, 0.36, 0.3), M['clay'], sub=3)
    w = c - RIGHT * 1.9 - BACK * 0.6                                                   # duri + mutswi (pestle)
    cyl((w.x, w.y, 0.3), 0.3, 0.6, M['wood'], r2=0.24, verts=16)
    cyl((w.x, w.y, 0.61), 0.28, 0.03, M['woodDark'], verts=16)
    rod((w.x - 0.05, w.y, 0.6), (w.x + 0.25, w.y + 0.1, 1.9), 0.05, M['wood'], verts=8)
    g = c + RIGHT * 2.3 + BACK * 1.2                                                   # dura: a granary on stone stilts
    for dx in (-0.4, 0.4):
        for dy in (-0.4, 0.4):
            cyl((g.x + dx, g.y + dy, 0.3), 0.12, 0.6, M['granite'], verts=8)
    cyl((g.x, g.y, 1.05), 0.7, 0.9, M['mud'], r2=0.62, verts=20, bv=0.03)
    cyl((g.x, g.y, 1.85), 0.95, 0.8, M['thatch'], r2=0.1, verts=20)
    for n in range(2):                                                                 # clay pots by the wall
        q = c - RIGHT * (0.2 - n * 0.5) + BACK * 0.1
        ball((q.x, q.y, 0.25), (0.22, 0.22, 0.25), M['clay'], sub=3)

def place_festival(c):
    """Rusununguko: Zimbabwe flags on poles, tall ngoma drums, an mbira player's bench, benches for the guests."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    s = c + BACK * 1.2
    box((s.x, s.y, 0.2), (3.2, 1.6, 0.4), M['wood'], bv=0.03)                         # the platform
    for k, dx in enumerate((-1.0, -0.55, -0.1)):                                       # ngoma: tall drums, skin on top
        d = s + RIGHT * dx
        hgt = 1.0 - k * 0.15
        cyl((d.x, d.y, 0.4 + hgt / 2), 0.2, hgt, M['woodDark'], r2=0.12, verts=14)
        cyl((d.x, d.y, 0.4 + hgt + 0.01), 0.21, 0.03, M['skin'], verts=14)
    m = s + RIGHT * 0.9                                                                # mbira in a calabash on a stool
    stool(m + Vector((0, 0, 0.4)))
    ball((m.x, m.y - 0.25, 0.75), (0.24, 0.2, 0.2), M['gold'], sub=2)
    box((m.x, m.y - 0.35, 0.82), (0.22, 0.04, 0.16), M['woodDark'], bv=0.01)
    flagpole(c - RIGHT * 2.6 + BACK * 0.6, name='ZwPoleA')
    flagpole(c + RIGHT * 2.2 - BACK * 0.2, name='ZwPoleB')
    log_bench(c - RIGHT * 0.9 - BACK * 1.3, L=1.5)
    log_bench(c + RIGHT * 0.9 - BACK * 1.3, L=1.5)

'''


def source():
    """igbo_village.py with the Masvingo look and the Shona places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'shona_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    # the village is in Zimbabwe: the school flies the Zimbabwe flag
    nga = """    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)"""
    zw = """    zw_flag(f.x + 0.47, f.y, 2.85, name='ZwSchool')"""
    if nga not in src:
        raise SystemExit('shona_village_src: flag code not found in igbo_village.py')
    src = src.replace(nga, zw, 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
