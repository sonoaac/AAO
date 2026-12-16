# The Somali town (a Marka-style coast town, 12/16, notes/somali-plan.md): the Igbo village script with a Somali look,
# shared by the town map (somali_village.py) and the lesson backdrops (somali_backdrops.py). Plain Python, no bpy:
# source() returns the patched text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (art/SOMALI_RESEARCH.md): pale coast sand, white-washed coral-stone houses with flat roofs, blue doors
# and shutters, acacia trees + coconut palms; the seven places:
#   1 Fagaaraha        the town square: a flat-topped acacia, benches, a shaah (tea) stall, a camel resting
#   2 Aqalka Awoowe    Awoowe Nuur's white house with a blue door, mats, stools, and a nomad aqal (mat hut) beside it
#   3 school+stall     the Igbo school with the SOMALIA flag (light blue, a white star)
#   4 Dukaanka Eedo    Eedo Sahra's shop: white walls, a blue band, blue shutters open on shelves of goods
#   5 Suuqa weyn       stalls under umbrellas, a line of garbasaar cloths, bananas, a fish table
#   6 Jikada Hooyo     the courtyard kitchen: a charcoal burjiko with a pot, the canjeero pan, the mooye mortar, a jar
#   7 Xuska Xorriyadda 1 July: a stage hung with light-blue and white bunting, durbaan drums, Somalia flags
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Somali patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # pale coast sand
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#eedfb8', '#e2cf9e', '#cfba86', '#a89a66'], bump=0.22, rough=1.0),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#f4e8ca', '#eadab4'], scale=0.6, bump=0.15),"),
    ("'swept': tex_mat('Swept', 'adobe', ['#e6cfa2', '#d6bb88'], scale=0.6, bump=0.12),",
     "'swept': tex_mat('Swept', 'adobe', ['#f0e2bc', '#e4d2a6'], scale=0.6, bump=0.12),"),
    # white-washed coral stone instead of red mud
    ("'adobe': tex_mat('Adobe', 'adobe', ['#d49a62', '#bf8550'], bump=0.2),",
     "'adobe': tex_mat('Adobe', 'adobe', ['#f1ede4', '#e2ddd0'], bump=0.1),"),
    # blue doors + shutters
    ("'door': tex_mat('Door', 'plank', ['#7b5a3a', '#5f4429', '#2a1c12'], scale=1.6, bump=0.5),",
     "'door': tex_mat('Door', 'plank', ['#3f7fbf', '#2f6aa8', '#1d4a7a'], scale=1.6, bump=0.4),"),
    # flat-roofed white houses, a few with zinc
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['adobe', 'adobe', 'plain', 'adobe', 'plain']"),
    ("            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='tile')",
     "            adobe_house(p, random.uniform(3.0, 3.6), random.uniform(2.0, 2.3), 2.2)"),
    # acacias + coconut palms
    ("            palm(p, random.uniform(0.85, 1.15), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)))",
     "            (acacia if random.random() < 0.5 else palm)(p, random.uniform(0.8, 1.0))"),
    # a sandy field instead of the red yam mounds
    ("'mound': mat('Mound', '#9c4e2b', vary=0.1, scale=3),", "'mound': mat('Mound', '#cfae74', vary=0.1, scale=3),"),
    # the school compound: a white-washed wall with a blue top instead of red mud
    ("box((p.x, p.y, h / 2), (sx, sy, h), mat('CompoundWall', '#c27a4b'), bv=0.04)",
     "box((p.x, p.y, h / 2), (sx, sy, h), mat('CompoundWall', '#eeeae0'), bv=0.04)"),
    ("'mudDark': tex_mat('MudDark', 'adobe', ['#94603e', '#7a4c31'], bump=0.3),",
     "'mudDark': tex_mat('MudDark', 'adobe', ['#3f7fbf', '#2f6aa8'], bump=0.1),"),
    # the Somali pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/somali/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/somali/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('so-fagaare', (150, 606)"),
    ("('ig-obi', (420, 604)", "('so-aqal', (420, 604)"),
    ("('ig-compound', (700, 600)", "('so-dugsi', (700, 600)"),
    ("('ig-shop', (760, 430)", "('so-dukaan', (760, 430)"),
    ("('ig-market', (480, 428)", "('so-suuq', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('so-jikada', (300, 262)"),
    ("('ig-festival', (720, 256)", "('so-xorriyad', (720, 256)"),
]

PLACES_CODE = r'''
# ── Somali places (somali_village_src.py) ───────────────────────────────────
M['white'] = mat('WhitePaint', '#f3f0e8', vary=0.03)
M['shopBlue'] = mat('ShopBlue', '#3f7fbf', vary=0.04)
M['skyBlue'] = mat('SkyBlue', '#4189dd', vary=0.03)
M['yellow'] = mat('Yellow', '#f2c318', vary=0.05)
M['green'] = mat('Green', '#2f8a4c', vary=0.05)
M['umbR'] = mat('UmbrellaRed', '#c8322c', vary=0.04)
M['umbB'] = mat('UmbrellaBlue', '#3f7fbf', vary=0.04)
M['clay'] = mat('ClayPot', '#8c4a2c', rough=0.7, vary=0.08)
M['reed'] = tex_mat('Reed', 'thatch', ['#d4b678', '#c9a86a', '#a8874e'], scale=2.0, bump=0.3)
M['fish'] = mat('Fish', '#c9ccc8', rough=0.45, vary=0.1)
M['camel'] = mat('Camel', '#c49a62', vary=0.08, scale=4)
M['bark'] = mat('AcaciaBark', '#5a4836', vary=0.12, scale=4)
M['metal'] = mat('Metal', '#3a3d40', rough=0.5, vary=0.05)
M['banana'] = mat('Banana', '#e8c832', rough=0.6, vary=0.06)

def so_flag(x, y, zc, wd=0.84, ht=0.56, name='So'):
    """The Somalia flag facing -y, centre (x, zc): light blue with a white five-pointed star."""
    box((x, y, zc), (wd, 0.03, ht), mat(name + 'Blue', '#4189dd', vary=0.02), bv=0)
    R, r = ht * 0.32, ht * 0.125
    pts = []
    for n in range(10):
        a = math.pi / 2 + n * math.pi / 5
        rr = R if n % 2 == 0 else r
        pts.append((x + rr * math.cos(a), y - 0.025, zc + rr * math.sin(a)))
    mesh_obj(name + 'Star', [(x, y - 0.025, zc)] + pts, [(0, 1 + n, 1 + (n + 1) % 10) for n in range(10)], mat(name + 'Star', '#ffffff', vary=0.0), solid=0.003)

def flagpole(p, h=3.2, name='SoPole'):
    cyl((p.x, p.y, h / 2), 0.04, h, M['cream'], verts=8)
    so_flag(p.x + 0.46, p.y, h - 0.32, 0.84, 0.56, name)

def acacia(p, s=1.0):
    """A flat-topped umbrella acacia (qurac): a leaning trunk that forks, a wide flat canopy."""
    top = Vector((p.x + 0.3 * s, p.y, 2.4 * s))
    rod((p.x, p.y, 0), tuple(top), 0.16 * s, M['bark'], r2=0.1 * s, verts=8)
    for k in range(4):
        a = k / 4 * math.tau + random.uniform(-0.4, 0.4)
        q = Vector((top.x + math.cos(a) * 1.1 * s, top.y + math.sin(a) * 1.1 * s, 3.0 * s))
        rod(tuple(top), tuple(q), 0.08 * s, M['bark'], r2=0.04 * s, verts=6)
    for (dx, dy, r) in [(0, 0, 1.9), (1.0, 0.4, 1.2), (-1.0, -0.2, 1.3), (0.2, 0.9, 1.1), (-0.3, -0.9, 1.1)]:
        ball((top.x + dx * s, top.y + dy * s, 3.15 * s), (r * s, r * s, 0.32 * s), M['leafDark'] if r < 1.2 else M['leaf'], sub=3, lumpy=0.18)

def bench(p, rot=0.0, L=1.6):
    box((p.x, p.y, 0.42), (L, 0.36, 0.06), M['wood'], rot=rot, bv=0.01)
    for t in (-0.4, 0.4):
        q = Vector((p.x + math.cos(rot) * t * L, p.y + math.sin(rot) * t * L, 0))
        box((q.x, q.y, 0.2), (0.06, 0.32, 0.4), M['woodDark'], rot=rot, bv=0)

def mat_on_ground(p, col, rot=0.0):
    box((p.x, p.y, 0.02), (1.0, 0.7, 0.03), col, rot=rot, bv=0)

def camel(p, rot=0.0, sitting=False):
    """A dromedary (geel): a long body with one hump, long legs, a curved neck and a small head."""
    ca, sa = math.cos(rot), math.sin(rot)
    def at(dx, dy, z): return (p.x + ca * dx - sa * dy, p.y + sa * dx + ca * dy, z)
    z0 = 0.55 if sitting else 1.35
    ball(at(0, 0, z0), (0.8 * abs(ca) + 0.4 * abs(sa), 0.8 * abs(sa) + 0.4 * abs(ca), 0.42), M['camel'], sub=2)
    ball(at(-0.05, 0, z0 + 0.42), (0.38, 0.38, 0.32), M['camel'], sub=2)              # the hump
    neck = at(0.95, 0, z0 + 0.75)
    rod(at(0.65, 0, z0 + 0.1), neck, 0.13, M['camel'], r2=0.09, verts=8)
    ball(at(1.15, 0, z0 + 0.8), (0.24, 0.12, 0.12), M['camel'], sub=2)               # the head
    if sitting:
        for dx in (-0.45, 0.45):
            for dy in (-0.3, 0.3):
                ball(at(dx, dy, 0.12), (0.22, 0.1, 0.1), M['camel'], sub=1)
    else:
        for dx in (-0.5, 0.5):
            for dy in (-0.22, 0.22):
                cyl(at(dx, dy, 0.5), 0.07, 1.0, M['camel'], r2=0.05, verts=6)

def aqal(c, r=1.2, h=1.5):
    """The nomad aqal: a dome of woven mats over bent sticks, a low doorway."""
    ball((c.x, c.y, 0.1), (r, r, h), M['reed'], sub=3, lumpy=0.06)
    for k in range(5):                                                                 # the mat seams
        a = k / 5 * math.pi
        rod((c.x + r * math.cos(a), c.y - r * math.sin(a) * 0.2, 0.2), (c.x, c.y, h + 0.05), 0.025, M['woodDark'], verts=4)
    box((c.x, c.y - r + 0.05, 0.4), (0.55, 0.1, 0.8), M['woodDark'], bv=0.02)

def shaah_stall(p):
    """A tea stall: a little table with a thermos and glasses, a charcoal burjiko with the kettle."""
    box((p.x, p.y, 0.7), (1.0, 0.6, 0.05), M['wood'], bv=0.01)
    for dx in (-0.42, 0.42):
        for dy in (-0.25, 0.25):
            cyl((p.x + dx, p.y + dy, 0.35), 0.03, 0.7, M['woodDark'], verts=6)
    cyl((p.x - 0.3, p.y, 0.88), 0.08, 0.3, M['umbR'], verts=12)
    for k in range(4):
        cyl((p.x + k * 0.12, p.y - 0.1, 0.77), 0.03, 0.08, M['glass'], verts=8)
    b = p + RIGHT * 0.9
    cyl((b.x, b.y, 0.15), 0.16, 0.3, M['metal'], r2=0.12, verts=12)
    ball((b.x, b.y, 0.33), (0.12, 0.12, 0.05), M['fire'], sub=1)
    cyl((b.x, b.y, 0.45), 0.12, 0.2, M['metal'], r2=0.09, verts=12)

def durbaan(p, hgt=0.6):
    cyl((p.x, p.y, hgt / 2), 0.22, hgt, M['woodDark'], r2=0.2, verts=14)
    cyl((p.x, p.y, hgt + 0.01), 0.23, 0.03, M['skin'], verts=14)
    for k in range(8):                                                                 # the lacing
        a = k * math.tau / 8
        rod((p.x + 0.23 * math.cos(a), p.y + 0.23 * math.sin(a), 0.05), (p.x + 0.23 * math.cos(a + 0.4), p.y + 0.23 * math.sin(a + 0.4), hgt), 0.012, M['cream'], verts=4)

def bunting(a, b, z, n=9):
    rod((a.x, a.y, z), (b.x, b.y, z), 0.012, M['cream'], verts=4)
    for k in range(n):
        q = a + (b - a) * ((k + 0.5) / n)
        m = M['skyBlue'] if k % 2 == 0 else M['white']
        mesh_obj('Pennant' + str(k), [(q.x - 0.12, q.y, z), (q.x + 0.12, q.y, z), (q.x, q.y, z - 0.28)], [(0, 1, 2)], m, solid=0.004)

def place_square(c):
    """Fagaaraha: the town square under a flat-topped acacia: benches, a shaah stall, a camel resting."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    acacia(c - RIGHT * 1.0 + BACK * 0.9, 1.0)
    bench(c + RIGHT * 0.6 - BACK * 0.8, rot=math.radians(15))
    bench(c - RIGHT * 1.9 - BACK * 0.9, rot=math.radians(-15), L=1.3)
    shaah_stall(c - RIGHT * 0.5 - BACK * 0.1)
    camel(c + RIGHT * 2.4 + BACK * 1.0, rot=math.radians(160), sitting=True)

def place_obi(c):
    """Aqalka Awoowe Nuur: his white house with a blue door, mats and stools out front, a nomad aqal beside it."""
    adobe_house(c + BACK * 1.3 + RIGHT * 0.8, 3.4, 2.2, 2.3)
    aqal(c - RIGHT * 2.0 + BACK * 0.9, 1.15, 1.45)
    d = c - BACK * 0.7
    mat_on_ground(d + RIGHT * 0.6, M['reed'], rot=math.radians(10))
    mat_on_ground(d - RIGHT * 0.5, M['reed'], rot=math.radians(-15))
    for k in range(3):
        stool(d + RIGHT * (k - 1) * 1.0 - BACK * 0.7)

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Dukaanka Eedo Sahra: white walls, a blue band, blue shutters open on shelves of goods, a bench."""
    w, d, h = 2.8, 2.0, 2.3
    box((c.x, c.y, h / 2), (w, d, h), M['white'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, 0.4), (w + 0.04, 0.04, 0.8), M['shopBlue'], bv=0)
    box((c.x, c.y, h + 0.08), (w + 0.2, d + 0.2, 0.12), M['white'], bv=0.02)
    box((c.x + 0.2, c.y - d / 2 - 0.03, 1.35), (1.6, 0.05, 0.8), M['woodDark'], bv=0)
    for sgn in (-1, 1):                                                                # the open blue shutters
        box((c.x + 0.2 + sgn * 1.2, c.y - d / 2 - 0.06, 1.35), (0.78, 0.05, 0.82), M['shopBlue'], bv=0.01)
    for row, z in enumerate((1.15, 1.5)):
        for k in range(5):
            col = [M['umbR'], M['cream'], M['yellow'], M['green']][(k + row) % 4]
            box((c.x - 0.35 + k * 0.28, c.y - d / 2 - 0.07, z), (0.2, 0.06, 0.24), col, bv=0.01)
    box((c.x + 0.2, c.y - d / 2 - 0.3, 0.9), (1.8, 0.45, 0.08), M['wood'], bv=0.02)
    bench(c - BACK * (d / 2 + 0.95), L=1.6)

def place_market(c):
    """Suuqa weyn: stalls under umbrellas, a line of garbasaar cloths, bananas, a fish table."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['umbR'], 'yam')
    stall(c + RIGHT * 2.3, M['umbB'], 'pepper')
    a = c + BACK * 1.8 - RIGHT * 1.6; b = c + BACK * 1.8 + RIGHT * 1.6
    for p in (a, b):
        cyl((p.x, p.y, 1.0), 0.05, 2.0, M['woodDark'], verts=6)
    rod(tuple(a + Vector((0, 0, 1.9))), tuple(b + Vector((0, 0, 1.9))), 0.02, M['woodDark'], verts=4)
    pals = [(M['skyBlue'], M['white']), (M['umbR'], M['yellow']), (M['green'], M['cream']), (M['teal'], M['gold']), (M['gold'], M['umbR'])]
    for k in range(5):                                                                 # garbasaar shawls: a colour with a border
        q = a + (b - a) * ((k + 0.5) / 5)
        base, edge = pals[k]
        box((q.x, q.y, 1.35), (0.52, 0.04, 1.05), base, bv=0)
        box((q.x, q.y - 0.025, 0.88), (0.52, 0.01, 0.1), edge, bv=0)
        box((q.x, q.y - 0.025, 1.82), (0.52, 0.01, 0.06), edge, bv=0)
    f = c - BACK * 1.2                                                                 # the fish table
    box((f.x, f.y, 0.7), (1.8, 0.8, 0.06), M['wood'], bv=0.01)
    for dx in (-0.8, 0.8):
        for dy in (-0.32, 0.32):
            cyl((f.x + dx, f.y + dy, 0.35), 0.04, 0.7, M['woodDark'], verts=6)
    for k in range(6):
        ball((f.x - 0.7 + (k % 3) * 0.35, f.y - 0.18 + (k // 3) * 0.36, 0.76), (0.15, 0.06, 0.03), M['fish'], sub=1)
    for k in range(4):                                                                 # bunches of Marka bananas
        g = f + RIGHT * (0.35 + (k % 2) * 0.3) + BACK * (-0.15 + (k // 2) * 0.3)
        for j in range(4):
            ball((g.x + j * 0.05, g.y, 0.78 + j * 0.01), (0.04, 0.13, 0.04), M['banana'], sub=1)

def place_kitchen(c):
    """Jikada Hooyo: the courtyard kitchen: a charcoal burjiko with a pot, the canjeero pan, the mooye mortar, a jar."""
    adobe_house(c + BACK * 1.2 - RIGHT * 0.6, 3.0, 2.0, 2.1)
    f = c - BACK * 0.6 + RIGHT * 0.6                                                   # the burjiko + the pot
    cyl((f.x, f.y, 0.17), 0.26, 0.34, M['metal'], r2=0.2, verts=14)
    ball((f.x, f.y, 0.36), (0.2, 0.2, 0.05), M['fire'], sub=1)
    cyl((f.x, f.y, 0.55), 0.3, 0.34, M['pot'], r2=0.26, verts=18)
    t = c - BACK * 0.5 + RIGHT * 1.7                                                   # the flat canjeero pan on a second stove
    cyl((t.x, t.y, 0.15), 0.2, 0.3, M['metal'], r2=0.16, verts=12)
    cyl((t.x, t.y, 0.33), 0.34, 0.04, M['pot'], verts=20)
    cyl((t.x, t.y, 0.36), 0.28, 0.01, M['cream'], verts=20)
    w = c - RIGHT * 1.9 - BACK * 0.6                                                   # the mooye mortar + pestle
    cyl((w.x, w.y, 0.3), 0.3, 0.6, M['wood'], r2=0.24, verts=16)
    cyl((w.x, w.y, 0.61), 0.28, 0.03, M['woodDark'], verts=16)
    rod((w.x - 0.05, w.y, 0.6), (w.x + 0.25, w.y + 0.1, 1.9), 0.05, M['wood'], verts=8)
    j = c - RIGHT * 0.6 + BACK * 0.1                                                   # the clay water jar
    ball((j.x, j.y, 0.35), (0.3, 0.3, 0.35), M['clay'], sub=3)
    cyl((j.x, j.y, 0.7), 0.12, 0.08, M['clay'], verts=12)

def place_festival(c):
    """Xuska Xorriyadda (1 July): a stage hung with light-blue and white bunting, durbaan drums, Somalia flags."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    s = c + BACK * 1.3
    box((s.x, s.y, 0.25), (4.0, 1.8, 0.5), M['white'], bv=0.04)                       # the stage
    box((s.x, s.y - 0.91, 0.25), (4.02, 0.04, 0.2), M['skyBlue'], bv=0)
    for dx in (-1.9, 1.9):
        cyl((s.x + dx, s.y + 0.7, 1.5), 0.05, 3.0, M['woodDark'], verts=6)
    bunting(Vector((s.x - 1.9, s.y + 0.7, 0)), Vector((s.x + 1.9, s.y + 0.7, 0)), 2.85)
    so_flag(s.x, s.y + 0.75, 2.0, 1.4, 0.9, 'SoStage')
    for k, dx in enumerate((-1.2, -0.5, 0.4)):
        durbaan(s + RIGHT * dx - BACK * 0.3 + Vector((0, 0, 0.5)), 0.55 if k != 1 else 0.7)
    a = c - RIGHT * 3.2 - BACK * 1.6; b = c + RIGHT * 3.2 - BACK * 1.6
    for p in (a, b):
        cyl((p.x, p.y, 1.3), 0.04, 2.6, M['woodDark'], verts=6)
    bunting(a, b, 2.5, 13)
    flagpole(c - RIGHT * 2.8 + BACK * 0.2, name='SoPoleA')
    flagpole(c + RIGHT * 2.5 - BACK * 0.3, name='SoPoleB')

'''


def source():
    """igbo_village.py with the Somali coast look and the Somali places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'somali_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    # the town is in Somalia: the school flies the Somalia flag
    nga = """    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)"""
    sn = """    so_flag(f.x + 0.47, f.y, 2.85, name='SoSchool')"""
    if nga not in src:
        raise SystemExit('somali_village_src: flag code not found in igbo_village.py')
    src = src.replace(nga, sn, 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
