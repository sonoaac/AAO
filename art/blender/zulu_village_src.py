# The Zulu homestead town (12/14, notes/zulu-plan.md): the Igbo village script with a KwaZulu-Natal look, shared by the
# town map (zulu_village.py) and the lesson backdrops (zulu_backdrops.py). Plain Python, no bpy: source() returns the
# patched text of igbo_village.py, which the caller execs inside Blender.
#
# What changes (art/ZULU_RESEARCH.md): green grassy ground with red-brown earth paths; round rondavels with white or
# pastel walls, a painted band and a conical thatch roof; a few square houses with tin roofs; acacia-like round trees,
# aloes, almost no palms; the seven places rebuilt:
#   1 Esigcawini   the square: a big shade tree, log benches in a ring, a swept circle
#   2 Endlunkulu   the great house: a large iqhugwane (beehive grass dome) beside the round isibaya (cattle kraal) of posts
#   3 school+stall the Igbo school with the South African flag and a red + white umbrella stall
#   4 Spaza        Baba Dube's bright yellow spaza with a red band, a burglar-barred hatch and a crate stack
#   5 Emakethe     stalls and a line of shweshwe cloths (indigo, brown, red with small white prints)
#   6 Kitchen      Mama's rondavel kitchen, the black three-legged pot on the fire outside, a green water tank
#   7 Umkhosi      the festival ground: cowhide shields on a rack, an isigubhu drum, bunting
# A patch = (old, new); every old text must be found, or the run stops (so an Igbo change can't drop a Zulu patch).
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PATCHES = [
    # green grass + red-brown earth, pastel plaster, golden grass thatch
    ("'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),",
     "'ground': tex_mat('Ground', 'ground', ['#9aa262', '#86924f', '#a5794e', '#6c7c40'], bump=0.25, rough=1.0),"),
    ("'adobe': tex_mat('Adobe', 'adobe', ['#d49a62', '#bf8550'], bump=0.2),",
     "'adobe': tex_mat('Adobe', 'adobe', ['#ede4d2', '#ddd2bc'], bump=0.18),"),
    ("'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15),",
     "'dust': tex_mat('Dust', 'adobe', ['#b9805a', '#a87250'], scale=0.6, bump=0.15),"),
    ("'swept': tex_mat('Swept', 'adobe', ['#e6cfa2', '#d6bb88'], scale=0.6, bump=0.12),",
     "'swept': tex_mat('Swept', 'adobe', ['#c69470', '#b6845f'], scale=0.6, bump=0.12),"),
    ("'thatch': tex_mat('Thatch', 'thatch', ['#c9aa6c', '#a88a52', '#6e5733'], bump=0.9),",
     "'thatch': tex_mat('Thatch', 'thatch', ['#c4a467', '#a3884f', '#6a5532'], bump=0.9),"),
    ("'mound': mat('Mound', '#9c4e2b', vary=0.1, scale=3),", "'mound': mat('Mound', '#7a4a2e', vary=0.12, scale=3),"),   # maize field soil
    ("HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']", "HOME_KINDS = ['round', 'round', 'plain', 'round', 'round']"),
    ("        if kind == 'round':\n            round_hut(p)", "        if kind == 'round':\n            rondavel(p)"),
    ("        if random.random() < 0.35:\n            palm(", "        if random.random() < 0.06:\n            palm("),
    # the Zulu pictures + place ids
    ("'ground': '/world/igbo/ground.webp'", "'ground': '/world/zulu/ground.webp'"),
    ("f'/world/igbo/place_{pid}.webp'", "f'/world/zulu/place_{pid}.webp'"),
    ("('ig-square', (150, 606)", "('zu-square', (150, 606)"),
    ("('ig-obi', (420, 604)", "('zu-great', (420, 604)"),
    ("('ig-compound', (700, 600)", "('zu-school', (700, 600)"),
    ("('ig-shop', (760, 430)", "('zu-spaza', (760, 430)"),
    ("('ig-market', (480, 428)", "('zu-market', (480, 428)"),
    ("('ig-kitchen', (300, 262)", "('zu-kitchen', (300, 262)"),
    ("('ig-festival', (720, 256)", "('zu-festival', (720, 256)"),
]

# Zulu builders, inserted just before the scene is built so PLACES (and the background homes) pick them up by name.
PLACES_CODE = r'''
# ── Zulu places (zulu_village_src.py) ───────────────────────────────────────
M['wallW'] = tex_mat('WallWhite', 'adobe', ['#f1ede2', '#e2dccd'], bump=0.16)
M['wallP'] = tex_mat('WallPink', 'adobe', ['#e8c4b8', '#d8b0a2'], bump=0.16)
M['wallB'] = tex_mat('WallBlue', 'adobe', ['#b9cfd8', '#a4bcc6'], bump=0.16)
M['wallG'] = tex_mat('WallGreen', 'adobe', ['#c7d6b0', '#b2c398'], bump=0.16)
M['band'] = mat('Band', '#7a3b2a', vary=0.05)
M['grass'] = tex_mat('GrassDome', 'thatch', ['#b89a5e', '#957b45', '#5f4c2b'], bump=1.0)
M['yellow'] = mat('Yellow', '#e7b928', vary=0.05)
M['white'] = mat('White', '#f3efe6', vary=0.03)
M['indigo'] = mat('Indigo', '#2b3f78', vary=0.05)
M['brown'] = mat('Brown', '#7a4a2a', vary=0.05)
M['tank'] = mat('Tank', '#3f6b3a', rough=0.6, vary=0.04)
M['hide'] = mat('Hide', '#f0e8d8', vary=0.05)
M['hideDark'] = mat('HideDark', '#3a2a20', vary=0.05)
M['aloe'] = mat('Aloe', '#5d7a5a', vary=0.1)
M['aloeF'] = mat('AloeFlower', '#d8552a', vary=0.05)

def rondavel(c, r=None, h=None):
    """A round house: white or pastel walls, a painted band at the foot, a wooden door, a conical thatch roof."""
    r = r or random.uniform(1.25, 1.5); h = h or random.uniform(1.6, 1.85)
    cyl((c.x, c.y, h / 2), r, h, random.choice((M['wallW'], M['wallW'], M['wallP'], M['wallB'], M['wallG'])), verts=28, bv=0.04)
    cyl((c.x, c.y, 0.2), r + 0.04, 0.4, M['band'], verts=28)
    box((c.x, c.y - r + 0.03, h * 0.4), (0.6, 0.1, h * 0.8), M['door'], bv=0.01)
    window((c.x + r * 0.62, c.y - r * 0.78, h * 0.58), 'front', w=0.36, hgt=0.36)
    cyl((c.x, c.y, h + 0.8), r + 0.6, 1.6, M['thatch'], r2=0.12, verts=28)
    cyl((c.x, c.y, h + 1.7), 0.14, 0.3, M['thatch'], r2=0.03, verts=10)

def aloe(p, s=1.0):
    """An aloe: a rosette of thick grey-green leaves and one red-orange flower spike."""
    for k in range(9):
        a = k * math.tau / 9
        rod((p.x, p.y, 0.05), (p.x + 0.5 * s * math.cos(a), p.y + 0.5 * s * math.sin(a), 0.45 * s), 0.07 * s, M['aloe'], r2=0.01, verts=5)
    rod((p.x, p.y, 0.2), (p.x, p.y, 1.3 * s), 0.025 * s, M['aloe'], verts=5)
    cyl((p.x, p.y, 1.35 * s), 0.08 * s, 0.3 * s, M['aloeF'], r2=0.02, verts=8)

def place_square(c):
    """Esigcawini: a swept circle under a big shade tree, log benches in a ring."""
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    big_tree(c + BACK * 1.4 - RIGHT * 0.6)
    for k in range(5):
        a = math.pi * (0.95 + k * 0.28)
        q = c + RIGHT * (2.2 * math.cos(a)) + BACK * (-0.2 + 1.6 * math.sin(a) * -1)
        rod((q.x - 0.55, q.y, 0.2), (q.x + 0.55, q.y, 0.2), 0.17, M['wood'], verts=8)
    aloe(c + RIGHT * 2.6 + BACK * 1.2, 0.9)

def place_obi(c):
    """Endlunkulu: a big iqhugwane (beehive grass house) and the round isibaya of posts for the cattle."""
    h = c - RIGHT * 1.2 + BACK * 0.4
    ball((h.x, h.y, 0.9), (2.0, 2.0, 2.3), M['grass'], sub=3)                                   # the beehive dome
    for k in range(6):                                                                         # binding rings of grass rope
        ball((h.x, h.y, 0.25 + k * 0.4), (2.02 - k * 0.05 * k, 2.02 - k * 0.05 * k, 0.05), M['woodDark'], sub=2)
    ball((h.x, h.y - 1.85, 0.0), (0.42, 0.3, 0.78), M['hideDark'], sub=2)                      # low arched doorway
    cyl((h.x, h.y, 0.02), 2.3, 0.04, M['swept'], verts=32)
    k = c + RIGHT * 2.0 + BACK * 0.2                                                           # isibaya: a ring of posts
    for n in range(22):
        a = n * math.tau / 22
        if 4.4 < a < 5.0:
            continue                                                                           # the gate gap
        cyl((k.x + 1.5 * math.cos(a), k.y + 1.5 * math.sin(a), 0.55), 0.08, 1.1 + random.uniform(-0.1, 0.15), M['woodDark'], verts=6)
    ball((k.x + 0.2, k.y + 0.3, 0.45), (0.7, 0.32, 0.35), M['hide'], sub=2)                    # a cow lying in the kraal
    ball((k.x + 0.85, k.y + 0.3, 0.6), (0.22, 0.18, 0.2), M['hideDark'], sub=2)

def place_school_market(c):
    _igbo_school_market(c)

def place_shop(c):
    """Baba Dube's spaza: bright yellow with a red band, a barred hatch with goods, crates."""
    w, d, h = 3.0, 2.2, 2.3
    box((c.x, c.y, h / 2), (w, d, h), M['yellow'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, h - 0.3), (w + 0.04, 0.04, 0.35), M['red'], bv=0)
    box((c.x, c.y, h + 0.08), (w + 0.25, d + 0.25, 0.1), M['zinc'], bv=0.02)
    box((c.x + 0.3, c.y - d / 2 - 0.02, 1.2), (1.6, 0.05, 0.9), M['woodDark'], bv=0)          # the hatch
    for row, z in enumerate((1.0, 1.35)):
        for k in range(5):
            col = [M['red'], M['white'], M['blue'], M['gold']][(k + row) % 4]
            box((c.x - 0.25 + k * 0.28, c.y - d / 2 - 0.06, z), (0.2, 0.06, 0.24), col, bv=0.01)
    for k in range(7):                                                                         # burglar bars
        box((c.x - 0.45 + k * 0.25, c.y - d / 2 - 0.1, 1.2), (0.03, 0.03, 0.9), M['zinc'], bv=0)
    box((c.x + 0.3, c.y - d / 2 - 0.3, 0.68), (1.8, 0.45, 0.08), M['wood'], bv=0.02)
    box((c.x - 1.1, c.y - d / 2 - 0.1, 0.62), (0.6, 0.5, 0.18), M['red'], bv=0.02)               # crate door
    for z, col in ((0.2, M['red']), (0.5, M['blue'])):                                         # crate stack
        box((c.x + 1.35 + 0.0, c.y - d / 2 - 0.5, z), (0.45, 0.35, 0.28), col, bv=0.02)

def place_market(c):
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['teal'], 'yam')
    stall(c + RIGHT * 2.3, M['red'], 'pepper')
    a = c + BACK * 1.8 - RIGHT * 1.6; b = c + BACK * 1.8 + RIGHT * 1.6                         # a line of shweshwe cloths
    for p in (a, b):
        cyl((p.x, p.y, 1.0), 0.05, 2.0, M['woodDark'], verts=6)
    rod(tuple(a + Vector((0, 0, 1.9))), tuple(b + Vector((0, 0, 1.9))), 0.02, M['woodDark'], verts=4)
    cols = [M['indigo'], M['brown'], M['red'], M['indigo'], M['brown']]
    for k in range(5):
        q = a + (b - a) * ((k + 0.5) / 5)
        box((q.x, q.y, 1.35), (0.55, 0.04, 1.05), cols[k], bv=0)
        for r in range(4):                                                                     # small white prints
            for s in range(3):
                box((q.x - 0.16 + s * 0.16, q.y - 0.025, 1.0 + r * 0.24), (0.06, 0.01, 0.06), M['white'], bv=0)

def place_kitchen(c):
    """Mama's kitchen: a pink rondavel, the black three-legged pot on a fire outside, firewood, a green water tank."""
    k = c + BACK * 0.9 - RIGHT * 0.6
    rondavel(k, 1.3, 1.7)
    f = c - BACK * 0.6 + RIGHT * 0.9
    ball((f.x, f.y, 0.12), (0.2, 0.2, 0.08), M['fire'], sub=1)
    ball((f.x, f.y, 0.55), (0.4, 0.4, 0.34), M['pot'], sub=3)                                   # ibhodwe
    for n in range(3):
        a = n * math.tau / 3 + 0.3
        rod((f.x + 0.25 * math.cos(a), f.y + 0.25 * math.sin(a), 0.3), (f.x + 0.32 * math.cos(a), f.y + 0.32 * math.sin(a), 0.0), 0.035, M['pot'], verts=6)
    for n in range(4):
        rod((f.x + 0.8, f.y - 0.5 + n * 0.12, 0.08), (f.x + 1.7, f.y - 0.3 + n * 0.12, 0.08), 0.06, M['wood'], verts=6)
    t = c + RIGHT * 2.0 + BACK * 1.0                                                           # water tank on a stand
    box((t.x, t.y, 0.3), (1.0, 1.0, 0.6), M['stone'], bv=0.04)
    cyl((t.x, t.y, 1.2), 0.5, 1.2, M['tank'], verts=20, bv=0.03)
    aloe(c - RIGHT * 2.4 - BACK * 0.6, 0.8)

def place_festival(c):
    """Umkhosi: cowhide shields on a rack, an isigubhu drum, bunting over the dance ground."""
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    r = c - RIGHT * 1.6 + BACK * 0.9
    rod((r.x - 1.3, r.y, 1.3), (r.x + 1.3, r.y, 1.3), 0.05, M['woodDark'], verts=6)
    for dx in (-1.3, 1.3):
        cyl((r.x + dx, r.y, 0.65), 0.06, 1.3, M['woodDark'], verts=6)
    for k in range(4):                                                                         # isihlangu: tall oval hide shields
        q = r + RIGHT * (-0.95 + k * 0.63)
        ball((q.x, q.y - 0.08, 0.95), (0.26, 0.05, 0.62), [M['hide'], M['hideDark']][k % 2], sub=2)
        for s in range(3):
            ball((q.x - 0.1 + s * 0.1, q.y - 0.13, 0.95), (0.04, 0.02, 0.2), [M['hideDark'], M['hide']][k % 2], sub=1)
        rod((q.x, q.y - 0.12, 0.25), (q.x, q.y - 0.12, 1.7), 0.02, M['woodDark'], verts=5)
    d = c + RIGHT * 1.8 - BACK * 0.2                                                           # isigubhu
    cyl((d.x, d.y, 0.35), 0.38, 0.7, M['wood'], verts=20)
    cyl((d.x, d.y, 0.71), 0.39, 0.03, M['skin'], verts=20)
    rod((d.x + 0.3, d.y - 0.2, 0.75), (d.x + 0.6, d.y - 0.4, 0.95), 0.025, M['woodDark'], verts=5)
    p1 = c - RIGHT * 3.4 - BACK * 0.9; p2 = c + RIGHT * 3.4 - BACK * 0.9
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
                     [M['red'], M['gold'], M['blue'], M['tank']][k % 4], solid=0.02)
        prev = pt

'''


def source():
    """igbo_village.py with the Zulu look and places."""
    path = os.path.join(HERE, 'igbo_village.py')
    src = open(path, encoding='utf-8').read()
    for old, new in PATCHES:
        if old not in src:
            raise SystemExit(f'zulu_village_src: patch not found in igbo_village.py: {old[:70]!r}')
        src = src.replace(old, new)
    marker = '# ── Build the scene'
    assert src.count(marker) == 1
    src = src.replace('def place_school_market(c):', 'def _igbo_school_market(c):', 1)
    src = src.replace("    stall(c + RIGHT * 2.4 - BACK * 0.9, M['gold'], 'tomato')", "    stall(c + RIGHT * 2.4 - BACK * 0.9, M['red'], 'tomato')", 1)
    # KwaZulu-Natal is in South Africa: the school flies the South African flag (red top, blue bottom, a green Y with
    # white edges, a black triangle with a gold edge at the hoist), not the Nigerian one
    nga = """    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)"""
    rsa = """    fx0, fx1, ztop, zbot = f.x + 0.06, f.x + 0.9, 3.12, 2.58
    zm = (ztop + zbot) / 2
    box(((fx0 + fx1) / 2, f.y, (ztop + zm) / 2), (fx1 - fx0, 0.03, ztop - zm), mat('RsaRed', '#d0312d', vary=0.02), bv=0)
    box(((fx0 + fx1) / 2, f.y, (zm + zbot) / 2), (fx1 - fx0, 0.03, zm - zbot), mat('RsaBlue', '#1d3e8a', vary=0.02), bv=0)
    def band(name, w, col, y0):
        # the Y: two arms from the hoist corners to the middle, then the bar to the fly end
        mx = fx0 + 0.3
        for k, (a, b) in enumerate((((fx0, ztop), (mx, zm)), ((fx0, zbot), (mx, zm)))):
            dz = w if a[1] > zm else -w
            mesh_obj(name + str(k), [(a[0], y0, a[1] - dz * 0.0), (a[0], y0, a[1] - dz), (b[0], y0, b[1] - w), (b[0], y0, b[1] + w)],
                     [(0, 1, 2, 3)], mat(name, col, vary=0.02), solid=0.005)
        box(((mx + fx1) / 2, y0, zm), (fx1 - mx, 0.005, w * 2), mat(name, col, vary=0.02), bv=0)
    band('RsaWhite', 0.1, '#f4f1e8', f.y - 0.018)
    band('RsaGreen', 0.065, '#1f7a3c', f.y - 0.024)
    mesh_obj('RsaGold', [(fx0, f.y - 0.03, ztop - 0.1), (fx0, f.y - 0.03, zbot + 0.1), (fx0 + 0.24, f.y - 0.03, zm)], [(0, 1, 2)],
             mat('RsaGold', '#f2b722', vary=0.02), solid=0.004)
    mesh_obj('RsaBlack', [(fx0, f.y - 0.035, ztop - 0.15), (fx0, f.y - 0.035, zbot + 0.15), (fx0 + 0.17, f.y - 0.035, zm)], [(0, 1, 2)],
             mat('RsaBlack', '#141414', vary=0.02), solid=0.004)"""
    if nga not in src:
        raise SystemExit('zulu_village_src: flag code not found in igbo_village.py')
    src = src.replace(nga, rsa, 1)
    return src.replace(marker, PLACES_CODE + marker, 1)
