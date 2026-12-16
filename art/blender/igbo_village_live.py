# Open-world village for the live mode (user 12/09: "an actual combination + free world, so free world like Lagos Life,
# actual interaction and movement like Sims, is the world it opens up after food: say walk out in the language, door
# opens, play becomes open world system").
#
# Ama Obodo seen from above with the SAME camera angle and metres-per-pixel as the live kitchen / market
# (igbo_kitchen_live.py: ortho 8.7 over 960 px), but 3.2x wider, so the app shows it bigger than the screen and the
# camera follows you. Houses, trees and the market come from igbo_village.py (same materials and builders).
#   middle row: Nne's house (your home, the kitchen inside), Ama Obodo square (big tree, bench), Emeka's shop
#   back row:   the Obi (Ichie Nnamdi), the Iri Ji ground (yam barn, drums), the school
#   front:      the well, Nne's yam farm with goats and hens, Ahịa Nkwọ behind its gate
#
#   blender -b -P art/blender/igbo_village_live.py -- <out_dir> <percent> <json_path>
#     village.webp = everything; vl_<name>.webp = each thing you can walk behind, cropped to its box (drawn by depth)
import sys, os, math, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
V_OUT = os.path.abspath(_a[0] if _a else 'village_out')
V_PCT = int(_a[1]) if len(_a) > 1 else 100
V_JSON = os.path.abspath(_a[2]) if len(_a) > 2 else None
V_ONLY = _a[3].split(',') if len(_a) > 3 else None
sys.argv = ['blender', '--', V_OUT, os.path.join(V_OUT, '_unused.json'), str(V_PCT), 'none']
_src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read()
exec(_src.split('# ── Build the scene')[0])          # materials M, helpers, house / tree / palm builders (no rendering)
random.seed(54)
use('Live')

# TIGHTER village (user 12/10: "feels like im walking too much"): every place keeps its size but sits S times as far
# from the middle (layout below is written at full spread; groups are slid inwards after building, roads are drawn
# at S, the JSON points move with their place). Old full-size version: Downloads/Afroslang_backups/village_1209.
# Rows keep more of their depth (SY) than columns (SX): tall roofs hide the ground behind them in this view, so the
# back road needs room. The market keeps a wider spread (SXM) so its stalls stay clear of the cross road.
SX, SY, SXM, SR = 0.8, 0.86, 0.92, 0.85              # columns, rows, market columns, swept-yard radius
K = 3.2 * SY                                        # times the kitchen frame
IW, IH = int(960 * K), int(720 * K)
ORTHO_V = 8.7 * K
TY = 1.5 * SY                                       # the camera looks at (0, TY)

# ── grouping: every thing you can walk behind becomes its own cropped layer ───
GROUPS, FLAT = {}, []
def grp(name, fn, *a, **kw):
    before = set(bpy.data.objects)
    r = fn(*a, **kw)
    new = [o for o in set(bpy.data.objects) - before if o.type == 'MESH']
    GROUPS.setdefault(name, []).extend(new)
    return r
def flat(fn, *a, **kw):
    before = set(bpy.data.objects)
    fn(*a, **kw)
    new = [o for o in set(bpy.data.objects) - before if o.type == 'MESH']
    FLAT.extend(new)
    return new
V = lambda x, y: Vector((x, y, 0))

# ── ground + roads ────────────────────────────────────────────────────────────
def ground():
    bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 0, 0)); link(bpy.context.object, M['ground'])
flat(ground)
def road(pts, w):
    pts = [(x * SX, y * SY) for x, y in pts]
    mesh_obj('RoadEdge', *strip(pts, w + 0.5, 0.01), M['dustEdge'])
    mesh_obj('Road', *strip(pts, w, 0.025), M['dust'])
def strip(pts, width, z):
    pts = [Vector((p[0], p[1], 0)) for p in pts]
    verts, faces = [], []
    for i, p in enumerate(pts):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, len(pts) - 1)]
        t = (b - a); t.normalize(); n = Vector((-t.y, t.x, 0))
        verts += [tuple(p + n * width / 2 + Vector((0, 0, z))), tuple(p - n * width / 2 + Vector((0, 0, z)))]
        if i:
            j = 2 * i; faces.append((j - 2, j - 1, j + 1, j))
    return verts, faces
R1, R2, R3 = -2.6, 6.6, 3.6                          # front road (y), back road (y), cross road (x)
flat(road, [(-16, R1), (16, R1)], 2.2)
flat(road, [(-16, R2), (16, R2)], 2.0)
flat(road, [(R3, -16), (R3, R2)], 2.0)
flat(road, [(-8.5, 0.6), (-8.5, R1)], 1.2)            # Nne's door to the road
flat(road, [(-8.0, 8.3), (-8.0, R2)], 1.1)            # the Obi to the back road
flat(road, [(-3.0, -5.4), (-1.0, R1)], 1.0)           # to the well
for _ in range(40):                                   # stepping stones along the roads
    if random.random() < 0.5:
        x, y = random.uniform(-13, 13), random.choice((R1, R2)) + random.choice((-1, 1)) * random.uniform(1.3, 1.6)
    else:
        x, y = R3 + random.choice((-1, 1)) * random.uniform(1.25, 1.5), random.uniform(-13, R2 - 1.5)
    def st(x=x, y=y):
        ob = ball((x, y, 0.03), (random.uniform(0.14, 0.24), random.uniform(0.11, 0.18), 0.05), M['stone'], sub=1)
        ob.rotation_euler = (0, 0, random.uniform(0, 3.1))
    flat(st)

# ── middle row ────────────────────────────────────────────────────────────────
HOME = V(-8.0, 2.3); HW, HD = 4.2, 2.8
grp('home', house, HOME, HW, HD, 2.2, M['mud'], roof='zinc', uli=True)
flat(lambda: cyl((-0.8, 2.0, 0.015), 3.2 * SR, 0.03, M['swept'], verts=40))         # Ama Obodo: the swept square
grp('tree', big_tree, V(-1.7, 2.6))
SQB = V(0.9, 1.5)
grp('bench', lambda: box((SQB.x, SQB.y, 0.22), (1.8, 0.45, 0.44), M['wood'], rot=math.radians(20), bv=0.12))
grp('stool', stool, V(-0.4, 0.6))
SHOP = V(8.6, 2.6)
grp('shop', place_shop, SHOP)

# ── back row ──────────────────────────────────────────────────────────────────
OBI = V(-8.0, 10.2)
grp('obi', place_obi, OBI)
def barn():
    b = V(-1.6, 11.0)
    for i in range(4):
        for j in range(2):
            p = b + Vector((i * 0.7 - 1.05, j * 0.7, 0)); cyl((p.x, p.y, 1.3), 0.07, 2.6, M['woodDark'], verts=6)
    for z in (0.9, 1.6, 2.3):
        for j in range(2):
            a = b + Vector((-1.1, j * 0.7, 0)); e = b + Vector((1.1, j * 0.7, 0))
            rod((a.x, a.y, z), (e.x, e.y, z), 0.045, M['wood'], verts=6)
            for k in range(5):
                q = a + (e - a) * ((k + 0.5) / 5); ball((q.x, q.y, z - 0.3), (0.12, 0.12, 0.28), M['yam'], sub=2)
flat(lambda: cyl((0.2, 10.4, 0.015), 3.6 * SR, 0.03, M['swept'], verts=40))
grp('barn', barn)
DRUM = V(1.6, 10.2)
def drums():
    d = DRUM
    cyl((d.x, d.y, 0.45), 0.36, 0.9, mat('Drum', '#7a4a2a', vary=0.1), r2=0.3, verts=16); cyl((d.x, d.y, 0.91), 0.37, 0.03, M['skin'], verts=16)
    cyl((d.x + 0.8, d.y, 0.32), 0.26, 0.64, mat('Drum2', '#8a5a35', vary=0.1), r2=0.22, verts=16); cyl((d.x + 0.8, d.y, 0.65), 0.27, 0.03, M['skin'], verts=16)
grp('drums', drums)
def bunting():
    p1, p2 = Vector((-3.4, 9.2, 0)), Vector((3.8, 9.2, 0))
    for p in (p1, p2):
        cyl((p.x, p.y, 1.7), 0.07, 3.4, M['woodDark'], verts=6)
    prev = None
    for k in range(15):
        t = k / 14; q = p1 + (p2 - p1) * t; z = 3.3 - 0.7 * math.sin(math.pi * t); pt3 = Vector((q.x, q.y, z))
        if prev is not None:
            rod(prev, pt3, 0.015, M['door'], verts=4)
        if 0 < k < 14:
            side = (p2 - p1).normalized() * 0.16
            mesh_obj('Flag', [tuple(pt3 - side), tuple(pt3 + side), (pt3.x, pt3.y, pt3.z - 0.42)], [(0, 1, 2)], [M['red'], M['gold'], M['leaf']][k % 3], solid=0.02)
        prev = pt3
grp('bunting', bunting)
SCH = V(8.0, 10.9)
def school():
    house(SCH, 3.8, 2.1, 2.0, M['plaster'], roof='zinc')
    box((SCH.x, SCH.y - 1.05 - 0.04, 0.52), (3.84, 0.04, 0.16), M['blue'], bv=0)
grp('school', school)
def board():
    g = V(10.3, 9.0)
    for dx in (-0.5, 0.5):
        cyl((g.x + dx, g.y, 0.6), 0.05, 1.2, M['woodDark'], verts=6)
    box((g.x, g.y, 1.05), (1.25, 0.08, 0.6), M['woodDark'], bv=0.02)
    box((g.x, g.y - 0.045, 1.05), (1.1, 0.02, 0.48), mat('Chalkboard', '#22382c', vary=0.03), bv=0)
    for k in range(3):
        box((g.x - 0.2 + k * 0.12, g.y - 0.06, 1.12 - k * 0.1), (0.5 - k * 0.12, 0.01, 0.03), M['cream'], bv=0)
grp('board', board)
def flagpole():
    f = V(5.4, 9.6)
    cyl((f.x, f.y, 1.6), 0.045, 3.2, M['cream'], verts=8); cyl((f.x, f.y, 0.08), 0.3, 0.16, M['stone'], verts=12)
    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)
grp('flagpole', flagpole)

# ── front: the well, the yam farm with goats + hens, the market ──────────────
WELL = V(-3.0, -6.6)
def well():
    cyl((WELL.x, WELL.y, 0.4), 0.72, 0.8, M['stone'], verts=24, bv=0.03)
    cyl((WELL.x, WELL.y, 0.79), 0.56, 0.03, mat('WellWater', '#1f3a44', rough=0.15, vary=0.02), verts=24)
    for dx in (-0.8, 0.8):
        cyl((WELL.x + dx, WELL.y, 0.95), 0.06, 1.9, M['woodDark'], verts=8)
    rod((WELL.x - 0.85, WELL.y, 1.8), (WELL.x + 0.85, WELL.y, 1.8), 0.05, M['wood'], verts=8)
    rod((WELL.x, WELL.y, 1.8), (WELL.x, WELL.y, 1.2), 0.008, M['woodDark'], verts=4)
    cyl((WELL.x, WELL.y, 1.1), 0.14, 0.2, mat('Bucket', '#4f7fa8', rough=0.4, vary=0.04), r2=0.11, verts=14)
    cyl((WELL.x + 0.95, WELL.y - 0.45, 0.16), 0.22, 0.32, mat('Udu', '#9c5530', vary=0.08), r2=0.12, verts=16)
grp('well', well)
FARM = (-12.2, -5.6, -9.6, -4.4)                     # x0, x1, y0, y1: yam mounds (a low block)
def farm():
    for i in range(5):
        for j in range(4):
            x = FARM[0] + 0.4 + i * 0.6; y = FARM[2] + 0.5 + j * 1.25
            ball((x, y, 0.08), (0.34, 0.34, 0.24), M['mound'], sub=2, lumpy=0.05)
            if (i + j) % 2 == 0:
                rod((x, y, 0.1), (x + 0.05, y + 0.05, 1.1), 0.02, M['wood'], verts=4)
                ball((x + 0.05, y + 0.05, 0.9), (0.2, 0.2, 0.22), M['leaf'], sub=2, lumpy=0.06)
FARM_OBJS = flat(farm)
def goat(p, a, col):
    ca, sa = math.cos(a), math.sin(a)
    R = lambda dx, dy, z: (p.x + dx * ca - dy * sa, p.y + dx * sa + dy * ca, z)
    body = mat('Goat' + col, col, vary=0.08)
    ob = ball(R(0, 0, 0.5), (0.42, 0.2, 0.2), body, sub=3); ob.rotation_euler.z = a
    for dx in (-0.28, 0.28):
        for dy in (-0.11, 0.11):
            cyl(R(dx, dy, 0.2), 0.035, 0.4, body, verts=6)
    ob = ball(R(0.5, 0, 0.72), (0.15, 0.09, 0.1), body, sub=2); ob.rotation_euler.z = a
    rod(R(0.4, 0, 0.55), R(0.5, 0, 0.7), 0.07, body, verts=8)
    for dy in (-0.05, 0.05):
        rod(R(0.47, dy, 0.8), R(0.38, dy * 1.6, 0.95), 0.018, mat('Horn', '#3a3028'), r2=0.006, verts=5)
    ball(R(0.6, 0, 0.66), (0.03, 0.03, 0.05), mat('Horn', '#3a3028'), sub=1)
def hen(p, a, col):
    ca, sa = math.cos(a), math.sin(a)
    R = lambda dx, dy, z: (p.x + dx * ca - dy * sa, p.y + dx * sa + dy * ca, z)
    body = mat('Hen' + col, col, vary=0.1)
    ball(R(0, 0, 0.24), (0.16, 0.11, 0.12), body, sub=2)
    ball(R(0.13, 0, 0.36), (0.065, 0.06, 0.07), body, sub=2)
    ball(R(0.14, 0, 0.44), (0.04, 0.012, 0.03), mat('Comb', '#c0392b'), sub=1)
    ball(R(0.2, 0, 0.36), (0.03, 0.015, 0.015), mat('Beak', '#e0a426'), sub=1)
    ob = ball(R(-0.16, 0, 0.32), (0.06, 0.03, 0.09), body, sub=1)
    for dy in (-0.04, 0.04):
        cyl(R(0, dy, 0.08), 0.012, 0.16, mat('Beak', '#e0a426'), verts=4)
ANIMALS = {'goat1': ('ewu', V(-6.6, -8.2), 0.4, '#e8e0d0'), 'goat2': ('ewu', V(-11.0, -10.6), 2.6, '#7a5a3a'),
           'hen1': ('okuko', V(-4.6, -4.4), 0.9, '#a0522d'), 'hen2': ('okuko', V(-5.4, -4.9), 3.5, '#f1ece2'),
           'hen3': ('okuko', V(5.6, 4.0), 2.0, '#8b3a1f')}
for k, (kind, p, a, col) in ANIMALS.items():
    grp(k, goat if kind == 'ewu' else hen, p, a, col)
MKT = V(8.3, -8.4)
flat(lambda: cyl((MKT.x, MKT.y, 0.015), 3.9 * SR, 0.03, M['swept'], verts=40))
for i, (dx, dy, umb, goods) in enumerate(((-2.4, 0.0, M['gold'], 'yam'), (0.0, 0.7, M['red'], 'tomato'), (2.4, 0.0, M['teal'], 'pepper'))):
    grp('stall%d' % i, stall, MKT + Vector((dx, dy, 0)), umb, goods)
GATE_Y = -5.0
def gate():
    for x in (6.6, 10.0):
        cyl((x, GATE_Y, 1.35), 0.13, 2.7, M['woodDark'], verts=10)
        for z in (0.6, 1.3, 2.0):
            cyl((x, GATE_Y, z), 0.15, 0.08, M['red'] if z != 1.3 else M['gold'], verts=10)
    box((8.3, GATE_Y, 2.75), (3.9, 0.18, 0.22), M['woodDark'], bv=0.03)
    box((8.3, GATE_Y - 0.1, 2.35), (2.2, 0.06, 0.5), M['cream'], bv=0.02)
    for k in range(5):
        box((7.5 + k * 0.4, GATE_Y - 0.14, 2.35), (0.22, 0.02, 0.3), [M['red'], M['gold'], M['leaf'], M['gold'], M['red']][k], bv=0)
grp('gate', gate)
TREEB = V(0.6, -11.9)
grp('tree2', round_tree, TREEB, 1.0)

# ── edges: palms, trees, bushes, a hut ───────────────────────────────────────
for i, (x, y, s) in enumerate(((-13.0, -11.5, 1.0), (-13.2, -0.2, 1.1), (-12.6, 5.2, 0.95), (13.2, -1.0, 1.05), (13.0, 5.6, 0.9),
                               (-4.6, 13.2, 1.1), (4.0, 13.6, 1.0), (12.9, -12.0, 1.0))):
    grp('palm%d' % i, palm, V(x, y), s, (random.uniform(-0.3, 0.3), random.uniform(-0.2, 0.2)))
for i, (x, y, s) in enumerate(((-4.8, 12.0, 1.0), (4.6, 12.4, 0.95), (-12.8, -7.8, 0.9), (12.6, -7.2, 0.85), (-5.4, 5.0, 0.7), (12.8, 9.2, 0.8))):
    grp('rtree%d' % i, round_tree, V(x, y), s)
for i, (x, y, s) in enumerate(((-11.2, 3.8, 0.8), (11.6, 4.6, 0.8), (-5.6, -1.0, 0.6), (5.4, -11.6, 0.7), (-3.4, 8.8, 0.6))):
    grp('bush%d' % i, bush, V(x, y), s)
grp('hut', round_hut, V(-12.6, 10.8))

# ── pull everything in towards the middle (S), keeping sizes ─────────────────
def off(x, y, m=False): return Vector((x * ((SXM if m else SX) - 1), y * (SY - 1), 0))
def sh(pt, a, m=False):
    """a point that belongs to the thing anchored at a: moves with it (m = in the market)"""
    d = off(a[0], a[1], m); return [round(pt[0] + d.x, 3), round(pt[1] + d.y, 3)]
MARKET = ('stall0', 'stall1', 'stall2', 'gate')
BARN, BUNT, GATEA = V(-1.6, 11.0), V(0.2, 9.2), V(8.3, GATE_Y)
ANCH = {'home': HOME, 'shop': SHOP, 'obi': OBI, 'school': SCH, 'well': WELL, 'gate': GATEA, 'drums': DRUM, 'bench': SQB,
        'stool': SQB, 'barn': BARN, 'bunting': BUNT, 'stall0': MKT, 'stall1': MKT, 'stall2': MKT, 'board': SCH, 'flagpole': SCH,
        **{k: p for k, (kind, p, _, _) in ANIMALS.items()}}
for name, objs in GROUPS.items():
    a = ANCH.get(name)
    if a is None:
        cs = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
        a = Vector((sum(c.x for c in cs) / len(cs), sum(c.y for c in cs) / len(cs), 0))
    d = off(a[0], a[1], name in MARKET or a[0] > 11)          # the right-hand edge trees stay clear of the market
    for o in objs:
        o.location += d
FC = V((FARM[0] + FARM[1]) / 2, (FARM[2] + FARM[3]) / 2)
for o in FLAT:
    if o.name.startswith('Road'):
        continue
    a = FC if o in FARM_OBJS else o.location
    o.location += off(a[0], a[1], (o.location - MKT).length < 0.5)
bpy.context.view_layer.update()

# ── light + camera ────────────────────────────────────────────────────────────
sd = bpy.data.lights.new('Sun', 'SUN'); sd.energy = 4.2; sd.angle = math.radians(3); sd.color = (1.0, 0.88, 0.72)
sun = bpy.data.objects.new('Sun', sd); scene.collection.objects.link(sun)
sun.rotation_euler = Vector((0.35, 0.7, -0.95)).to_track_quat('-Z', 'Y').to_euler()
wd = bpy.data.worlds.new('W'); wd.use_nodes = True
wd.node_tree.nodes['Background'].inputs['Color'].default_value = (*lin('#c9d6e6'), 1)
wd.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.75
scene.world = wd
cd = bpy.data.cameras.new('LiveCam'); cd.type = 'ORTHO'; cd.ortho_scale = ORTHO_V; cd.clip_end = 400
cam = bpy.data.objects.new('LiveCam', cd); scene.collection.objects.link(cam)
d = Vector((0.0, 7.15, -7.0)).normalized()                                # the live kitchen's view direction
tgt = Vector((0.0, TY, 0.0)); cam.location = tgt - d * 60
cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
scene.camera = cam
scene.render.engine = 'CYCLES'; scene.cycles.samples = 64; scene.cycles.use_denoising = True
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
    for dv in prefs.devices:
        dv.use = True
    scene.cycles.device = 'GPU'
except Exception:
    pass
scene.view_settings.view_transform = 'Standard'
scene.render.resolution_x, scene.render.resolution_y = IW, IH
scene.render.resolution_percentage = V_PCT
scene.render.image_settings.file_format = 'WEBP'; scene.render.image_settings.quality = 78
bpy.context.view_layer.update()

def P(x, y, z=0.0):
    co = world_to_camera_view(scene, cam, Vector((x, y, z))); return [round(co.x * 100, 3), round((1 - co.y) * 100, 3)]
def boxof(pts):
    s = [P(*p) for p in pts]
    return {'x0': round(min(q[0] for q in s), 3), 'y0': round(min(q[1] for q in s), 3), 'x1': round(max(q[0] for q in s), 3), 'y1': round(max(q[1] for q in s), 3)}
def bx(x0, x1, y0, y1, z0, z1, a=None, m=False):
    """a box around a thing (full-spread coords), moved in with its anchor a (default: its own middle)"""
    a = a if a is not None else ((x0 + x1) / 2, (y0 + y1) / 2)
    dx, dy = off(a[0], a[1], m).x, off(a[0], a[1], m).y
    return boxof([(x + dx, y + dy, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)])
def corners(objs):
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    for o in objs:
        oe = o.evaluated_get(dg)
        out += [tuple(oe.matrix_world @ Vector(c)) for c in oe.bound_box]
    return out
def foot(objs):
    """ground footprint (x0, x1, y0, y1) of the parts that touch the ground"""
    c = [p for p in corners(objs) if p[2] < 0.7]
    low = [o for o in objs if min(q[2] for q in corners([o])) < 0.6]
    c = corners(low) or c
    xs, ys = [p[0] for p in c], [p[1] for p in c]
    return min(xs), max(xs), min(ys), max(ys)

o0, ox, oy, up = P(0, 0), P(1, 0), P(0, 1), P(0, 0, 1)
occ, blocks = {}, []
for name, objs in GROUPS.items():
    x0, x1, y0, y1 = foot(objs)
    if name.startswith('palm') or name.startswith('rtree') or name in ('tree', 'tree2'):    # trees block at the trunk only
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        tr = 0.45 if name.startswith(('rtree', 'tree')) else 0.3
        x0, x1, y0, y1 = cx - tr, cx + tr, cy - tr, cy + tr
    if name.startswith(('hen', 'goat')):
        x0, x1, y0, y1 = (x0 + x1) / 2 - 0.15, (x0 + x1) / 2 + 0.15, (y0 + y1) / 2 - 0.15, (y0 + y1) / 2 + 0.15
    if name == 'gate':                                                          # only the two posts block
        gx, gy = off(GATEA.x, GATEA.y, True).x, off(GATEA.x, GATEA.y, True).y
        blocks += [[round(6.45 + gx, 2), round(6.75 + gx, 2), round(GATE_Y - 0.15 + gy, 2), round(GATE_Y + 0.15 + gy, 2)],
                   [round(9.85 + gx, 2), round(10.15 + gx, 2), round(GATE_Y - 0.15 + gy, 2), round(GATE_Y + 0.15 + gy, 2)]]
    elif name != 'bunting':
        blocks.append([round(x0, 2), round(x1, 2), round(y0, 2), round(y1, 2)])
    if name == 'bunting':
        bxx, byy = off(BUNT.x, BUNT.y).x, off(BUNT.x, BUNT.y).y
        blocks += [[round(-3.5 + bxx, 2), round(-3.3 + bxx, 2), round(9.1 + byy, 2), round(9.3 + byy, 2)],
                   [round(3.7 + bxx, 2), round(3.9 + bxx, 2), round(9.1 + byy, 2), round(9.3 + byy, 2)]]
    b = boxof(corners(objs))
    m = 0.3
    occ[name] = {'y': round(y0, 2), 'box': {'x0': max(0, b['x0'] - m), 'y0': max(0, b['y0'] - m), 'x1': min(100, b['x1'] + m), 'y1': min(100, b['y1'] + m)}}
_fd = off(FC.x, FC.y)
blocks.append([round(FARM[0] + _fd.x, 2), round(FARM[1] + _fd.x, 2), round(FARM[2] + _fd.y, 2), round(FARM[3] + _fd.y, 2)])

def tag(x, y, z, m=False): return P(x * (SXM if m else SX), y * SY, z)
out = {
    'w': IW, 'h': IH, 'k': K,
    'proj': {'o': o0, 'ex': [ox[0] - o0[0], ox[1] - o0[1]], 'ey': [oy[0] - o0[0], oy[1] - o0[1]]},
    'upPct': round(o0[1] - up[1], 3),
    'bounds': [round(-12.8 * SX, 2), round(12.8 * SX, 2), round(-12.4 * SY, 2), round(9.6 * SY, 2)],
    'blocks': blocks,
    'spawn': {'home': sh([-8.5, 0.15], HOME), 'market': sh([8.3, -4.3], GATEA, True), 'start': sh([-8.5, 0.15], HOME)},
    # places: stand point, tap box, depth, name tag point, curriculum stage (lessons there)
    'places': {
        'home': {'at': sh([-8.5, 0.2], HOME), 'box': bx(HOME.x - HW / 2, HOME.x + HW / 2, HOME.y - HD / 2, HOME.y + HD / 2, 0, 3.3), 'y': HOME.y * SY - HD / 2, 'tag': tag(HOME.x, HOME.y, 4.4), 'stage': 5},
        'square': {'at': sh([0.0, -0.4], SQB), 'box': bx(-3.2, -0.2, 1.6, 3.6, 0, 4.6, (-1.7, 2.6)), 'y': 1.6 + 2.6 * (SY - 1), 'tag': tag(-1.7, 2.6, 5.2), 'stage': 0},
        'shop': {'at': sh([8.6, 0.6], SHOP), 'box': bx(SHOP.x - 1.6, SHOP.x + 1.6, SHOP.y - 1.8, SHOP.y + 1.1, 0, 3.0, SHOP), 'y': SHOP.y * SY - 1.6, 'tag': tag(SHOP.x, SHOP.y, 3.9), 'stage': 3},
        'obi': {'at': sh([-8.0, 7.9], OBI), 'box': bx(OBI.x - 2.3, OBI.x + 2.3, OBI.y - 1.9, OBI.y + 1.4, 0, 3.6, OBI), 'y': OBI.y * SY - 1.9, 'tag': tag(OBI.x, OBI.y, 4.4), 'stage': 1},
        'school': {'at': sh([7.6, 8.7], SCH), 'box': bx(SCH.x - 1.9, SCH.x + 1.9, SCH.y - 1.1, SCH.y + 1.1, 0, 3.1), 'y': SCH.y * SY - 1.1, 'tag': tag(SCH.x, SCH.y, 3.9), 'stage': 2},
        'festival': {'at': sh([-1.6, 9.5], BARN), 'box': bx(-2.8, -0.4, 10.8, 11.9, 0, 2.6, BARN), 'y': 10.8 + BARN.y * (SY - 1), 'tag': tag(-1.6, 11.2, 3.4), 'stage': 6},
        'market': {'at': sh([8.3, -4.3], GATEA, True), 'box': bx(6.4, 10.2, GATE_Y - 0.3, GATE_Y + 0.3, 0, 2.9, GATEA, True), 'y': GATE_Y * SY, 'tag': tag(8.3, GATE_Y, 3.4, True), 'stage': 4},
        'well': {'at': sh([-3.0, -5.45], WELL), 'box': bx(WELL.x - 0.9, WELL.x + 0.9, WELL.y - 0.75, WELL.y + 0.75, 0, 1.95), 'y': WELL.y * SY - 0.72, 'tag': tag(WELL.x, WELL.y, 2.4)},
        'drums': {'at': sh([2.0, 9.4], DRUM), 'box': bx(DRUM.x - 0.4, DRUM.x + 1.1, DRUM.y - 0.4, DRUM.y + 0.4, 0, 1.0, DRUM), 'y': DRUM.y * SY - 0.36},
        'bench': {'at': sh([SQB.x, SQB.y - 0.55], SQB), 'box': bx(SQB.x - 0.9, SQB.x + 0.9, SQB.y - 0.35, SQB.y + 0.35, 0, 0.5), 'y': SQB.y * SY - 0.3},
        **{k: {'at': sh([p.x - 0.75, p.y - 0.25], p), 'box': bx(p.x - 0.55, p.x + 0.55, p.y - 0.4, p.y + 0.4, 0, 0.95 if kind == 'ewu' else 0.55, p),
               'y': p.y * SY - 0.2, 'animal': kind} for k, (kind, p, _, _) in ANIMALS.items()},
    },
    'seats': {'bench': sh([SQB.x, SQB.y - 0.02], SQB)},
    # villagers: where they stand / walk (the app walks them between these)
    'npcs': {
        'elder': {'p': sh([-5.9, 9.0], OBI), 'route': []},
        'obinna': {'p': sh([0.6, 8.9], DRUM), 'route': []},
        'woman': {'p': sh([-2.4, -5.3], WELL), 'route': [sh([-2.4, -5.3], WELL)] + [[round(x * SX, 2), round(y * SY, 2)] for x, y in ((0.4, -0.6), (6.2, -3.8), (6.0, 0.6), (0.4, -0.6))]},
        'ugo': {'p': sh([6.2, 8.1], SCH), 'route': [sh([6.2, 8.1], SCH)] + [[round(x * SX, 2), round(y * SY, 2)] for x, y in ((2.0, 5.6), (-4.0, 5.8), (-1.0, -1.4), (2.0, 5.6))]},
    },
    'occluders': occ,
}

def render(name, show, transparent, border=None):
    for o in bpy.data.objects:
        if o.type != 'MESH':
            continue
        o.hide_render = transparent and o in FLAT
        o.is_holdout = transparent and o not in show and o not in FLAT
    scene.render.film_transparent = transparent
    scene.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    scene.render.use_border = border is not None; scene.render.use_crop_to_border = border is not None
    if border:
        scene.render.border_min_x, scene.render.border_max_x = border['x0'] / 100, border['x1'] / 100
        scene.render.border_min_y, scene.render.border_max_y = 1 - border['y1'] / 100, 1 - border['y0'] / 100
    scene.render.filepath = os.path.join(V_OUT, name + '.webp')
    bpy.ops.render.render(write_still=True)
    print('rendered', name, os.path.getsize(scene.render.filepath) // 1024, 'KB')

os.makedirs(V_OUT, exist_ok=True)
if not V_ONLY or 'village' in V_ONLY:
    render('village', [], False)
for name, objs in GROUPS.items():
    if not V_ONLY or name in V_ONLY:
        render('vl_' + name, objs, True, occ[name]['box'])
if V_JSON:
    os.makedirs(os.path.dirname(V_JSON), exist_ok=True)
    json.dump(out, open(V_JSON, 'w'), indent=1)
print('groups', len(GROUPS), 'blocks', len(blocks))
print('done village live')
