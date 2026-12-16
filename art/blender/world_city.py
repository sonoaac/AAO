# The GAMING world (user 12/10): one big African city that every server is a copy of. It is NOT for learning (lessons
# stay as they are); it is for meeting people and playing, in English / French. A district per region around a shared
# plaza (user's pick "Districts per region"):
#   top    North Africa     white flat-roof houses, blue doors, a domed hall, date palms
#   left   West Africa      mud walls + zinc roofs, a market with umbrellas, palms
#   middle Africa Plaza     paved round plaza, fountain, benches, two big shade trees
#   right  East Africa      coral-stone flat houses with carved doors, acacias
#   bottom left  Central Africa   tin-roof houses, banana plants, thick green
#   bottom right Southern Africa  painted rondavels (bright bands), aloes
# Same camera angle as the Igbo village / kitchen (so the character is drawn the same way), fewer pixels per metre.
#   blender -b -P art/blender/world_city.py -- <out_dir> <percent> <json_path> [only,names]
#     city.webp = everything; wc_<name>.webp = each thing you can walk behind (cropped, drawn by depth)
import sys, os, math, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
C_OUT = os.path.abspath(_a[0] if _a else 'city_out')
C_PCT = int(_a[1]) if len(_a) > 1 else 100
C_JSON = os.path.abspath(_a[2]) if len(_a) > 2 else None
C_ONLY = _a[3].split(',') if len(_a) > 3 else None
sys.argv = ['blender', '--', C_OUT, os.path.join(C_OUT, '_unused.json'), str(C_PCT), 'none']
_src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read()
exec(_src.split('# ── Build the scene')[0])          # materials M, helpers, house / tree / palm builders (no rendering)
exec('def plantain' + _src.split('def plantain')[1].split('\ndef ')[0])
random.seed(1963)
use('City')

HW_, HD_ = 32.0, 27.0                               # half width / depth of the city (metres)
PXM = 78                                            # pixels per metre at 100%
ORTHO = 2 * HW_ + 2
IW = int(ORTHO * PXM); IH = int(IW * 0.86)
K = ORTHO / 8.7                                     # times the live kitchen's frame (the app keeps people the same size)
TY = 0.0

GROUPS, FLAT = {}, []
def grp(name, fn, *a, **kw):
    before = set(bpy.data.objects)
    r = fn(*a, **kw)
    GROUPS.setdefault(name, []).extend(o for o in set(bpy.data.objects) - before if o.type == 'MESH')
    return r
def flat(fn, *a, **kw):
    before = set(bpy.data.objects)
    fn(*a, **kw)
    FLAT.extend(o for o in set(bpy.data.objects) - before if o.type == 'MESH')
V = lambda x, y: Vector((x, y, 0))

# ── materials only this city uses ─────────────────────────────────────────────
M['white'] = tex_mat('WhiteWash', 'adobe', ['#efe9dc', '#e0d8c6'], bump=0.12)
M['bluedoor'] = mat('BlueDoor', '#2f6fa6', vary=0.05)
M['coral'] = tex_mat('Coral', 'adobe', ['#e3d3b4', '#cdb994'], bump=0.35)
M['paving'] = tex_mat('Paving', 'brick', ['#d9b98a', '#c49a6a', '#ecd8b6'], scale=1.6, bump=0.3)
M['road'] = tex_mat('Asphalt', 'adobe', ['#8e8677', '#7f786b'], scale=0.5, bump=0.1)
M['water'] = mat('Fountain', '#3f7f95', rough=0.15, vary=0.03)
M['grass'] = tex_mat('Grass', 'leaf', ['#6f8f4a', '#5f7f3f', '#86a35a'], scale=0.5, bump=0.2)
M['tin'] = tex_mat('Tin', 'zinc', ['#b9785a', '#8f8a7e', '#a05a3a'], bump=0.4, rough=0.5, metal=0.3)
M['aloe'] = mat('Aloe', '#5d8a6a', vary=0.15, scale=4)
M['redearth'] = tex_mat('RedEarth', 'ground', ['#c98a5a', '#b9774a', '#a86c44', '#8f7a4a'], bump=0.2, rough=1.0)
M['palesand'] = tex_mat('PaleSand', 'ground', ['#ead2a4', '#dfc493', '#d4b884', '#c9b07a'], bump=0.15, rough=1.0)
M['lawn'] = tex_mat('Lawn', 'ground', ['#8ea25a', '#7f964e', '#9aac66', '#6f8a44'], bump=0.2, rough=1.0)
M['shopwall'] = tex_mat('ShopWall', 'adobe', ['#f0dcc0', '#e4ccaa'], bump=0.12)
PAINT = [mat('Paint' + c, c, vary=0.02) for c in ('#1f6fb5', '#d7262f', '#f2b705', '#1d8a4c', '#2a2a2a')]

# ── ground, roads, the plaza ──────────────────────────────────────────────────
def ground():
    bpy.ops.mesh.primitive_plane_add(size=160, location=(0, 0, 0)); link(bpy.context.object, M['ground'])
flat(ground)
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
def road(pts, w):
    mesh_obj('RoadEdge', *strip(pts, w + 0.6, 0.01), M['dustEdge'])
    mesh_obj('Road', *strip(pts, w, 0.025), M['road'])
flat(road, [(-40, 0), (40, 0)], 3.0)                  # the east-west avenue through the plaza
flat(road, [(0, -34), (0, 34)], 3.0)                  # the north-south avenue
flat(road, [(-40, -9.5), (40, -9.5)], 2.2)           # the southern street (Central / Southern districts)
flat(road, [(-40, 10.5), (40, 10.5)], 2.2)           # the northern street
def patch(x0, x1, y0, y1, m):                                   # each district has its own ground
    mesh_obj('Patch', [(x0, y0, 0.012), (x1, y0, 0.012), (x1, y1, 0.012), (x0, y1, 0.012)], [(0, 1, 2, 3)], m)
flat(patch, -36, 36, 11.6, 30, M['palesand'])                 # North
flat(patch, -36, -1.5, -8.4, 9.4, M['redearth'])              # West
flat(patch, 1.5, 36, -8.4, 9.4, M['palesand'])               # East
flat(patch, -36, -1.5, -30, -10.6, M['lawn'])                 # Central
flat(patch, 1.5, 36, -30, -10.6, M['lawn'])                   # Southern
flat(lambda: cyl((0, 0, 0.03), 7.2, 0.06, M['paving'], verts=64))          # Africa Plaza
flat(lambda: cyl((0, 0, 0.035), 7.5, 0.05, M['stone'], verts=64))
def fountain():
    cyl((0, 0, 0.35), 2.0, 0.7, M['stone'], verts=40, bv=0.04)
    cyl((0, 0, 0.66), 1.8, 0.05, M['water'], verts=40)
    cyl((0, 0, 1.1), 0.35, 1.0, M['stone'], verts=16)
    cyl((0, 0, 1.65), 0.9, 0.12, M['stone'], verts=24)
    cyl((0, 0, 1.72), 0.75, 0.04, M['water'], verts=24)
    for k in range(5):                                            # five region stones round the basin, each its colour
        a = k / 5 * math.tau + 0.3
        box((2.45 * math.cos(a), 2.45 * math.sin(a), 0.25), (0.5, 0.5, 0.5), PAINT[k], rot=a, bv=0.06)
grp('fountain', fountain)
BENCHES = [(-4.6, -3.2, 0.6), (4.6, -3.2, -0.6), (-4.6, 3.4, -0.6), (4.6, 3.4, 0.6)]
for i, (x, y, r) in enumerate(BENCHES):
    grp('bench%d' % i, lambda x=x, y=y, r=r: box((x, y, 0.22), (1.8, 0.45, 0.44), M['wood'], rot=r, bv=0.12))
grp('shade1', big_tree, V(-9.5, 5.5))
grp('shade2', big_tree, V(9.5, -5.0))

# ── North Africa (top band) ───────────────────────────────────────────────────
def white_house(c, w=3.8, d=2.6, h=2.6):
    box((c.x, c.y, h / 2), (w, d, h), M['white'], bv=0.08)
    box((c.x, c.y, h + 0.12), (w + 0.12, d + 0.12, 0.24), M['white'], bv=0.05)
    box((c.x - w * 0.22, c.y - d / 2 - 0.04, h * 0.38), (0.85, 0.06, h * 0.76), M['bluedoor'], bv=0.01)
    ball((c.x - w * 0.22, c.y - d / 2 - 0.04, h * 0.76), (0.42, 0.03, 0.3), M['bluedoor'], sub=1)
    for dx in (0.15, 0.35):
        box((c.x + dx * w, c.y - d / 2 - 0.04, h * 0.6), (0.42, 0.05, 0.5), M['bluedoor'], bv=0.01)
def domed_hall(c):
    box((c.x, c.y, 1.7), (6.0, 4.2, 3.4), M['white'], bv=0.08)
    ball((c.x, c.y, 3.4), (1.9, 1.9, 1.6), M['white'], sub=4)
    for dx in (-2.0, 0.0, 2.0):
        box((dx + c.x, c.y - 2.12, 1.2), (1.0, 0.06, 2.0), M['teal'], bv=0.01)
        ball((dx + c.x, c.y - 2.12, 2.2), (0.5, 0.04, 0.4), M['teal'], sub=1)
def date_palm(p):
    palm(p, 1.15, (0.08, 0.05))
for i, (x, y) in enumerate(((-22, 17), (-14.5, 19), (14, 18.5), (22.5, 16.5))):
    grp('nhouse%d' % i, white_house, V(x, y))
grp('hall', domed_hall, V(-2.0, 19.5))
for i, (x, y) in enumerate(((-26, 22.5), (-8, 14.5), (7.5, 14.0), (26.5, 22.5), (18, 23.5))):
    grp('dpalm%d' % i, date_palm, V(x, y))

# ── West Africa (left) ────────────────────────────────────────────────────────
grp('whouse0', house, V(-25.0, 4.6), 4.0, 2.6, 2.2, M['mud'], roof='zinc', uli=True)
grp('whouse1', adobe_house, V(-17.5, 5.2))
grp('whouse2', shack, V(-27.0, -4.4))
for i, (dx, umb, goods) in enumerate(((-19.5, M['gold'], 'yam'), (-16.5, M['red'], 'tomato'), (-13.5, M['teal'], 'pepper'))):
    grp('wstall%d' % i, stall, V(dx, -4.6), umb, goods)
for i, (x, y) in enumerate(((-30.5, 7.5), (-21.5, 8.6), (-11.5, 6.5))):
    grp('wpalm%d' % i, palm, V(x, y), 1.0, (random.uniform(-0.3, 0.3), random.uniform(-0.2, 0.2)))

# ── East Africa (right) ───────────────────────────────────────────────────────
def coral_house(c, w=4.0, d=2.8, h=2.8):
    box((c.x, c.y, h / 2), (w, d, h), M['coral'], bv=0.06)
    box((c.x, c.y, h + 0.15), (w + 0.15, d + 0.15, 0.3), M['coral'], bv=0.04)
    box((c.x, c.y - d / 2 - 0.06, h * 0.4), (1.1, 0.12, h * 0.8), M['door'], bv=0.02)            # the carved door
    for dz in (0.25, 0.55, 0.85):
        box((c.x, c.y - d / 2 - 0.13, h * 0.8 * dz), (1.0, 0.02, 0.06), M['gold'], bv=0)
    box((c.x, c.y - d / 2 - 0.06, h * 0.84), (1.3, 0.16, 0.16), M['woodDark'], bv=0.02)
    window((c.x + w * 0.3, c.y - d / 2 - 0.03, h * 0.6), 'front')
def acacia(p, s=1.0):
    rod((p.x, p.y, 0), (p.x + 0.3 * s, p.y, 2.4 * s), 0.16 * s, M['woodDark'], r2=0.1 * s, verts=8)
    for dx, dy in ((-0.9, 0.2), (0.9, -0.2), (0.0, 0.6)):
        rod((p.x + 0.3 * s, p.y, 2.3 * s), (p.x + dx * s, p.y + dy * s, 2.9 * s), 0.07 * s, M['woodDark'], verts=6)
    for k in range(6):
        a = k / 6 * math.tau
        ball((p.x + 1.3 * s * math.cos(a), p.y + 0.9 * s * math.sin(a), 3.0 * s), (1.2 * s, 1.0 * s, 0.32 * s), M['leafDark'], sub=3, lumpy=0.1)
    ball((p.x, p.y, 3.1 * s), (1.6 * s, 1.3 * s, 0.38 * s), M['leaf'], sub=3, lumpy=0.12)
for i, (x, y) in enumerate(((17.0, 5.0), (25.0, 4.6), (16.0, -4.6), (25.5, -4.2))):
    grp('ehouse%d' % i, coral_house, V(x, y))
for i, (x, y) in enumerate(((11.5, 6.5), (30.0, 0.8), (21.0, 8.5))):
    grp('acacia%d' % i, acacia, V(x, y), 1.0)

# ── Central Africa (bottom left) ─────────────────────────────────────────────
def tin_house(c, w=3.8, d=2.6, h=2.2):
    box((c.x, c.y, h / 2), (w, d, h), M['mud'], bv=0.06)
    box((c.x, c.y, 0.2), (w + 0.05, d + 0.05, 0.4), M['mudDark'], bv=0.03)
    box((c.x - w * 0.15, c.y - d / 2 - 0.04, h * 0.4), (0.8, 0.06, h * 0.8), M['teal'], bv=0.01)
    window((c.x + w * 0.27, c.y - d / 2 - 0.03, h * 0.6), 'front')
    gable(c, w + 0.7, d + 0.8, 1.0, M['tin'], h)
for i, (x, y) in enumerate(((-24.0, -15.5), (-15.5, -16.0), (-9.0, -19.5), (-20.0, -23.0))):
    grp('chouse%d' % i, tin_house, V(x, y))
for i, (x, y) in enumerate(((-28.5, -13.0), (-11.0, -12.5), (-27.5, -21.0), (-11.5, -22.5), (-4.0, -21.5))):
    grp('banana%d' % i, plantain, V(x, y), 1.2)
for i, (x, y) in enumerate(((-30.5, -17.5), (-19.5, -12.2), (-14.5, -24.5))):
    grp('cbush%d' % i, bush, V(x, y), 0.9)

# ── Southern Africa (bottom right) ───────────────────────────────────────────
def rondavel(c, r=1.6, h=1.9, k=0):
    cyl((c.x, c.y, h / 2), r, h, M['white'], verts=32, bv=0.04)
    for j, z in enumerate((0.35, 0.75, 1.35)):                                  # painted bands, Ndebele colours
        cyl((c.x, c.y, z), r + 0.015, 0.16 if j != 1 else 0.3, PAINT[(k + j) % 5], verts=32)
    box((c.x, c.y - r + 0.02, h * 0.42), (0.8, 0.12, h * 0.84), M['door'], bv=0.01)
    cyl((c.x, c.y, h + 0.85), r + 0.6, 1.7, M['thatch'], r2=0.12, verts=32)
def aloe(p):
    for k in range(9):
        a = k / 9 * math.tau
        rod((p.x, p.y, 0.05), (p.x + 0.55 * math.cos(a), p.y + 0.55 * math.sin(a), 0.75), 0.07, M['aloe'], r2=0.01, verts=5)
    rod((p.x, p.y, 0.3), (p.x, p.y, 1.6), 0.03, M['woodDark'], verts=5)
    ball((p.x, p.y, 1.7), (0.1, 0.1, 0.22), M['red'], sub=1)
for i, (x, y) in enumerate(((9.5, -18.5), (15.5, -16.0), (23.0, -15.0), (12.0, -22.5), (20.5, -22.5))):
    grp('rond%d' % i, rondavel, V(x, y), 1.6, 1.9, i)
for i, (x, y) in enumerate(((5.0, -12.5), (19.0, -12.4), (27.5, -19.5), (6.5, -24.0), (28.5, -12.8))):
    grp('aloe%d' % i, aloe, V(x, y))

# ── the city: two-storey shops round the plaza, street lamps, more homes ─────
def shop_block(c, w=5.2, d=3.2, awn=None):
    h = 4.6
    box((c.x, c.y, h / 2), (w, d, h), M['shopwall'], bv=0.06)
    box((c.x, c.y, h + 0.12), (w + 0.12, d + 0.12, 0.24), M['shopwall'], bv=0.04)
    box((c.x, c.y - d / 2 - 0.06, 1.15), (w * 0.8, 0.08, 2.1), M['glass'], bv=0.01)          # shop window
    box((c.x, c.y - d / 2 - 0.55, 2.45), (w * 0.9, 1.0, 0.08), awn or M['red'], rot=0, bv=0.02)   # awning
    for dx in (-0.3, 0.0, 0.3):
        window((c.x + dx * w, c.y - d / 2 - 0.03, 3.5), 'front', w=0.7, hgt=0.7)
    box((c.x, c.y - d / 2 - 0.45, 3.0), (w * 0.85, 0.9, 0.06), M['woodDark'], bv=0.01)        # balcony
for i, (x, y, awn) in enumerate(((-8.2, 12.6, M['teal']), (8.2, 12.6, M['gold']), (-8.0, -12.8, M['red']), (8.0, -12.8, M['teal']))):
    grp('shop%d' % i, shop_block, V(x, y), 5.2, 3.2, awn)
def lamp(p):
    cyl((p.x, p.y, 1.7), 0.06, 3.4, M['pot'], verts=8)
    rod((p.x, p.y, 3.3), (p.x + 0.5, p.y, 3.45), 0.04, M['pot'], verts=6)
    ball((p.x + 0.55, p.y, 3.35), (0.18, 0.18, 0.12), M['cream'], sub=2)
for i, (x, y) in enumerate(((-28, 1.9), (-12, 1.9), (12, -1.9), (28, -1.9), (1.9, 22), (-1.9, -22), (-20, 12.0), (20, -11.0))):
    grp('lamp%d' % i, lamp, V(x, y))
for i, (x, y) in enumerate(((-29, 17.5), (29, 17.0), (-18.5, 23.5), (8.0, 21.5))):
    grp('nhouseB%d' % i, white_house, V(x, y), 3.4, 2.4, 2.4)
grp('whouse3', house, V(-30.0, 4.4), 3.4, 2.4, 2.0, M['mudDark'], roof='zinc')
grp('whouse4', round_hut, V(-23.0, -5.0))
for i, (x, y) in enumerate(((30.5, 5.0), (30.5, -4.6))):
    grp('ehouseB%d' % i, coral_house, V(x, y), 3.2, 2.6, 2.6)
grp('chouse4', tin_house, V(-28.5, -24.0), 3.4, 2.4, 2.0)
grp('chouse5', tin_house, V(-6.5, -24.0), 3.4, 2.4, 2.0)
for i, (x, y) in enumerate(((27.5, -16.0), (4.5, -19.0), (28.0, -24.5))):
    grp('rondB%d' % i, rondavel, V(x, y), 1.4, 1.8, i + 2)

# ── light + camera (the village's view direction) ────────────────────────────
sd = bpy.data.lights.new('Sun', 'SUN'); sd.energy = 4.2; sd.angle = math.radians(3); sd.color = (1.0, 0.88, 0.72)
sun = bpy.data.objects.new('Sun', sd); scene.collection.objects.link(sun)
sun.rotation_euler = Vector((0.35, 0.7, -0.95)).to_track_quat('-Z', 'Y').to_euler()
wd = bpy.data.worlds.new('W'); wd.use_nodes = True
wd.node_tree.nodes['Background'].inputs['Color'].default_value = (*lin('#c9d6e6'), 1)
wd.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.75
scene.world = wd
cd = bpy.data.cameras.new('CityCam'); cd.type = 'ORTHO'; cd.ortho_scale = ORTHO; cd.clip_end = 500
cam = bpy.data.objects.new('CityCam', cd); scene.collection.objects.link(cam)
d = Vector((0.0, 7.15, -7.0)).normalized()
tgt = Vector((0.0, TY, 0.0)); cam.location = tgt - d * 80
cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
scene.camera = cam
scene.render.engine = 'CYCLES'; scene.cycles.samples = 48; scene.cycles.use_denoising = True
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
scene.render.resolution_percentage = C_PCT
scene.render.image_settings.file_format = 'WEBP'; scene.render.image_settings.quality = 80
bpy.context.view_layer.update()

def P(x, y, z=0.0):
    co = world_to_camera_view(scene, cam, Vector((x, y, z))); return [round(co.x * 100, 3), round((1 - co.y) * 100, 3)]
def boxof(pts):
    s = [P(*p) for p in pts]
    return {'x0': round(min(q[0] for q in s), 3), 'y0': round(min(q[1] for q in s), 3), 'x1': round(max(q[0] for q in s), 3), 'y1': round(max(q[1] for q in s), 3)}
def bx(x0, x1, y0, y1, z0, z1): return boxof([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)])
def corners(objs):
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    for o in objs:
        oe = o.evaluated_get(dg)
        out += [tuple(oe.matrix_world @ Vector(c)) for c in oe.bound_box]
    return out
def foot(objs):
    low = [o for o in objs if min(q[2] for q in corners([o])) < 0.6]
    c = corners(low) or corners(objs)
    xs, ys = [p[0] for p in c], [p[1] for p in c]
    return min(xs), max(xs), min(ys), max(ys)

o0, ox, oy, up = P(0, 0), P(1, 0), P(0, 1), P(0, 0, 1)
occ, blocks = {}, []
TRUNK = ('palm', 'dpalm', 'wpalm', 'acacia', 'shade', 'banana', 'aloe')
for name, objs in GROUPS.items():
    x0, x1, y0, y1 = foot(objs)
    if name.startswith(TRUNK):                                                  # trees block at the trunk only
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if name.startswith(('palm', 'dpalm', 'wpalm', 'acacia')):
            cs = [p for p in corners(objs) if p[2] < 0.5]; cx = sum(p[0] for p in cs) / len(cs); cy = sum(p[1] for p in cs) / len(cs)
        tr = 0.45 if name.startswith('shade') else 0.3
        x0, x1, y0, y1 = cx - tr, cx + tr, cy - tr, cy + tr
    blocks.append([round(x0, 2), round(x1, 2), round(y0, 2), round(y1, 2)])
    b = boxof(corners(objs)); m = 0.3
    occ[name] = {'y': round(y0, 2), 'box': {'x0': max(0, b['x0'] - m), 'y0': max(0, b['y0'] - m), 'x1': min(100, b['x1'] + m), 'y1': min(100, b['y1'] + m)}}

# districts: where you appear (by the region of the language you learn), the name tag, the tap area
DIST = {
    'plaza':   {'at': [0.0, -3.0], 'tag': (0.0, 7.6, 1.0), 'area': (-7.5, 7.5, -7.5, 7.5)},
    'north':   {'at': [0.0, 13.0], 'tag': (0.0, 24.5, 2.5), 'area': (-30, 30, 12, 26)},
    'west':    {'at': [-20.0, 0.0], 'tag': (-22.0, 9.0, 3.0), 'area': (-31, -9, -8, 9)},
    'east':    {'at': [19.0, 0.0], 'tag': (21.0, 9.5, 3.5), 'area': (9, 31, -8, 9)},
    'central': {'at': [-14.0, -9.5], 'tag': (-17.0, -25.5, 1.0), 'area': (-31, -2, -26, -11)},
    'south':   {'at': [14.0, -9.5], 'tag': (17.0, -25.5, 1.0), 'area': (2, 31, -26, -11)},
}
out = {
    'w': IW, 'h': IH, 'k': round(K, 3),
    'proj': {'o': o0, 'ex': [ox[0] - o0[0], ox[1] - o0[1]], 'ey': [oy[0] - o0[0], oy[1] - o0[1]]},
    'upPct': round(o0[1] - up[1], 3),
    'bounds': [-31.5, 31.5, -26.0, 25.5],
    'blocks': blocks,
    'spawn': {k: v['at'] for k, v in DIST.items()},
    'districts': {k: {'at': v['at'], 'tag': P(*v['tag']), 'area': list(v['area'])} for k, v in DIST.items()},
    'places': {
        'fountain': {'at': [0.0, -2.6], 'box': bx(-2.0, 2.0, -2.0, 2.0, 0, 1.8), 'y': -2.0},
        **{'bench%d' % i: {'at': [x, y - 0.6], 'box': bx(x - 0.9, x + 0.9, y - 0.35, y + 0.35, 0, 0.5), 'y': y - 0.3}
           for i, (x, y, _) in enumerate(BENCHES)},
    },
    'seats': {'bench%d' % i: [x, y - 0.02] for i, (x, y, _) in enumerate(BENCHES)},
    'npcs': {},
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
    scene.render.filepath = os.path.join(C_OUT, name + '.webp')
    bpy.ops.render.render(write_still=True)
    print('rendered', name, os.path.getsize(scene.render.filepath) // 1024, 'KB')

os.makedirs(C_OUT, exist_ok=True)
if C_JSON:
    os.makedirs(os.path.dirname(C_JSON), exist_ok=True)
    json.dump(out, open(C_JSON, 'w'), indent=1)
if not C_ONLY or 'city' in C_ONLY:
    render('city', [], False)
for name, objs in GROUPS.items():
    if not C_ONLY or name in C_ONLY:
        render('wc_' + name, objs, True, occ[name]['box'])
print('groups', len(GROUPS), 'blocks', len(blocks), 'size', IW, IH)
print('done city')
