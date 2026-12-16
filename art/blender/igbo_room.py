# Igbo picture-scene room (12/07): a Sims-style cutaway bedroom at dusk for the "do what she says" scenes
# (user: "girl in her room, door open, girl says close door, next scene door closes").
#
#   blender -b -P art/blender/igbo_room.py -- <out_dir> [percent]
#
# Writes room_<door>_<lamp>.webp for door in (open, half, closed) x lamp in (on, off): 960 x 600 at 100 %,
# plus hotspots.json (door / lantern centres + boxes in % of the image) for the tap targets.
# The woman is NOT in these renders: she is the woman sprites (igbo_people.py) laid over them, so her
# pose can change (stand / cheer / oops) without rendering every combination.
# Words: mechie / meghee ọnụ ụzọ (close / open the door), mụnye / gbanyụọ ọkụ (light / put out the lantern).
import sys, os, math, json, random
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else 'room_out')
PERCENT = int(argv[1]) if len(argv) > 1 else 100
os.makedirs(OUT, exist_ok=True)
random.seed(3)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)

MATS = {}
def mat(name, hexc, rough=0.7, emit=0.0, emit_hex=None, metal=0.0):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(hexc), 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*lin(emit_hex or hexc), 1)
        b.inputs['Emission Strength'].default_value = emit
    MATS[name] = m
    return m

def stripes(name, cols, scale=6.0, rough=0.8):
    """Woven-cloth look (akwete / george) from a wave texture through a constant colour ramp."""
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord'); wv = nt.nodes.new('ShaderNodeTexWave')
    wv.inputs['Scale'].default_value = scale; wv.wave_profile = 'SAW'
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
    e = ramp.color_ramp.elements
    while len(e) < len(cols):
        e.new(0.5)
    for i, c in enumerate(cols):
        e[i].position = i / len(cols); e[i].color = (*lin(c), 1)
    nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
    nt.links.new(wv.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    MATS[name] = m
    return m

def link(ob, m, bevel=0.0):
    ob.data.materials.append(m)
    if bevel:
        mod = ob.modifiers.new('B', 'BEVEL'); mod.width = bevel; mod.segments = 2
    for p in ob.data.polygons:
        p.use_smooth = bevel > 0
    return ob

def box(c, s, m, bevel=0.012, name='Box', rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=rot)
    ob = bpy.context.object; ob.name = name; ob.scale = s
    bpy.ops.object.transform_apply(scale=True)
    return link(ob, m, bevel)

def cyl(c, r, d, m, verts=32, name='Cyl'):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d, location=c)
    ob = bpy.context.object; ob.name = name
    link(ob, m); [setattr(p, 'use_smooth', True) for p in ob.data.polygons]
    return ob

def ball(c, s, m, name='Ball'):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1, location=c)
    ob = bpy.context.object; ob.name = name; ob.scale = s
    link(ob, m); [setattr(p, 'use_smooth', True) for p in ob.data.polygons]
    return ob

# ── Materials ────────────────────────────────────────────────────────────────
WALL = mat('Wall', '#e9c9a0', rough=0.9)               # warm painted plaster
WALL2 = mat('WallLow', '#b9784e', rough=0.9)           # darker dado band
FLOOR = mat('Floor', '#8a5a3a', rough=0.6)             # polished cement / tile floor
TRIM = mat('Trim', '#5a3523', rough=0.5)
DOOR = mat('Door', '#7a4a2a', rough=0.55)
PANEL = mat('DoorPanel', '#5e3820', rough=0.55)
BRASS = mat('Brass', '#c9a227', rough=0.3, metal=0.9)
OUTSIDE = mat('Outside', '#f2b77a', emit=1.6, emit_hex='#f6c08a')   # dusk light in the corridor / yard
SKY = mat('Dusk', '#f0a070', emit=2.2, emit_hex='#f4a878')
WOOD = mat('Wood', '#6b4228', rough=0.6)
SHEET = mat('Sheet', '#f4ede0', rough=0.85)
AKWETE = stripes('Akwete', ['#6e1430', '#d9a520', '#1f5f3a', '#d9a520'], scale=7)
RUG = stripes('Rug', ['#b3121f', '#f1d27a', '#2b3a6b', '#f1d27a'], scale=1.2)
GLASS = mat('Glass', '#ffffff', rough=0.05)
METAL = mat('LanternMetal', '#3a3f45', rough=0.4, metal=0.8)
FLAME_ON = mat('FlameOn', '#ffb648', emit=18, emit_hex='#ffb040')
GLOBE_ON = mat('GlobeOn', '#ffe2a8', rough=0.1, emit=3.0, emit_hex='#ffcf80')
GLOBE_OFF = mat('GlobeOff', '#d9d2c2', rough=0.15)
WICK_OFF = mat('WickOff', '#2a2420', rough=0.9)

# ── Room shell: floor, back wall (with the doorway), left wall (with the window) ─────────────
W, D, H = 6.0, 5.0, 2.8                                 # x -3..3, y -2..3, z 0..2.8
box((0, 0.5, -0.05), (W, D, 0.1), FLOOR, 0, 'Floor')
DX0, DX1, DH = 0.55, 1.45, 2.1                          # doorway in the back wall
BY = 3.0
box(((-3 + DX0) / 2, BY, H / 2), (DX0 + 3, 0.16, H), WALL, 0, 'BackWallL')
box(((DX1 + 3) / 2, BY, H / 2), (3 - DX1, 0.16, H), WALL, 0, 'BackWallR')
box(((DX0 + DX1) / 2, BY, (DH + H) / 2), (DX1 - DX0, 0.16, H - DH), WALL, 0, 'BackWallTop')
box((-3, 0.5, H / 2), (0.16, D, H), WALL, 0, 'LeftWall')
for (c, s) in [((-1.2 + DX0 / 2 - 0.3, BY - 0.085, 0.45), (DX0 + 3, 0.02, 0.9)), ((1.45 + 0.775, BY - 0.085, 0.45), (1.55, 0.02, 0.9)),
               ((-2.915, 0.5, 0.45), (0.02, D, 0.9))]:
    box(c, s, WALL2, 0, 'Dado')
for (c, s) in [((0, BY - 0.09, 0.05), (W, 0.03, 0.1)), ((-2.91, 0.5, 0.05), (0.03, D, 0.1))]:
    box(c, s, TRIM, 0.004, 'Skirting')
# door frame
box((DX0 - 0.04, BY - 0.02, DH / 2), (0.08, 0.22, DH), TRIM, 0.006, 'FrameL')
box((DX1 + 0.04, BY - 0.02, DH / 2), (0.08, 0.22, DH), TRIM, 0.006, 'FrameR')
box(((DX0 + DX1) / 2, BY - 0.02, DH + 0.04), (DX1 - DX0 + 0.16, 0.22, 0.08), TRIM, 0.006, 'FrameTop')
# what you see through the open door: the warm compound outside at dusk
box((1.0, BY + 0.9, 1.2), (1.6, 0.1, 2.4), OUTSIDE, 0, 'Yard')
box((1.0, BY + 0.45, -0.02), (1.6, 0.9, 0.04), mat('YardGround', '#a8643a', rough=1), 0, 'YardGround')
ball((1.5, BY + 0.75, 0.35), (0.35, 0.2, 0.4), mat('Bush', '#2f5a34', rough=0.9), 'Bush')

# the door leaf, hinged on the left jamb; swings into the room
hinge = bpy.data.objects.new('Hinge', None); scene.collection.objects.link(hinge)
hinge.location = (DX0 + 0.02, BY - 0.06, 0)
leaf = [box((DX0 + 0.02 + 0.44, BY - 0.06, 1.03), (0.88, 0.05, 2.04), DOOR, 0.01, 'DoorLeaf')]
for zc in (0.55, 1.45):
    for side in (-1, 1):
        leaf.append(box((DX0 + 0.46, BY - 0.06 + side * 0.03, zc), (0.62, 0.012, 0.7), PANEL, 0.006, 'DoorPanel'))
leaf.append(ball((DX0 + 0.8, BY - 0.13, 1.0), (0.035, 0.035, 0.035), BRASS, 'Knob'))
for ob in leaf:
    ob.parent = hinge; ob.matrix_parent_inverse = hinge.matrix_world.inverted()

# window on the left wall (dusk sky) with wooden louvres half open
WY, WZ = 0.4, 1.45
box((-3.0, WY, WZ), (0.17, 1.3, 1.0), SKY, 0, 'WindowSky')
for k in range(5):
    box((-2.9, WY, WZ - 0.4 + k * 0.2), (0.05, 1.25, 0.04), WOOD, 0.004, 'Louvre')
box((-2.9, WY, WZ + 0.54), (0.08, 1.46, 0.08), TRIM, 0.004, 'WinTop')
box((-2.9, WY, WZ - 0.54), (0.1, 1.46, 0.08), TRIM, 0.004, 'WinSill')
for sy in (-1, 1):
    box((-2.9, WY + sy * 0.69, WZ), (0.08, 0.08, 1.16), TRIM, 0.004, 'WinSide')

# bed along the left wall: wooden frame, white sheet, akwete cloth, pillows
box((-2.05, 1.9, 0.22), (1.5, 2.1, 0.3), WOOD, 0.02, 'BedFrame')
box((-2.05, 1.9, 0.45), (1.42, 2.02, 0.18), SHEET, 0.05, 'Mattress')
box((-2.05, 1.55, 0.56), (1.46, 1.2, 0.05), AKWETE, 0.02, 'Wrapper')
box((-2.05, 2.94, 0.75), (1.55, 0.08, 0.9), WOOD, 0.02, 'Headboard')
for sx in (-0.35, 0.35):
    ball((-2.05 + sx, 2.65, 0.6), (0.3, 0.16, 0.09), SHEET, 'Pillow')

# rug, side table + hurricane lantern (right of the door), a stool, a calendar and a mirror
cyl((0.2, 0.6, 0.005), 1.2, 0.01, RUG, 48, 'Rug').scale = (1.0, 0.75, 1)
LX, LY = 2.25, 2.45
box((LX, LY, 0.36), (0.8, 0.6, 0.05), WOOD, 0.01, 'TableTop')
for sx in (-0.3, 0.3):
    for sy in (-0.22, 0.22):
        box((LX + sx, LY + sy, 0.17), (0.05, 0.05, 0.34), WOOD, 0.005, 'TableLeg')
LZ = 0.385
cyl((LX, LY, LZ + 0.04), 0.12, 0.08, METAL, 32, 'LanternBase')
cyl((LX, LY, LZ + 0.085), 0.07, 0.01, METAL, 24, 'LanternCollar')
globe = ball((LX, LY, LZ + 0.2), (0.085, 0.085, 0.12), GLOBE_OFF, 'LanternGlobe')
cyl((LX, LY, LZ + 0.33), 0.06, 0.04, METAL, 24, 'LanternCap')
for sx in (-1, 1):
    box((LX + sx * 0.11, LY, LZ + 0.2), (0.012, 0.012, 0.28), METAL, 0, 'LanternGuard')
bpy.ops.mesh.primitive_torus_add(major_radius=0.1, minor_radius=0.008, location=(LX, LY, LZ + 0.42), rotation=(math.radians(90), 0, 0))
link(bpy.context.object, METAL); bpy.context.object.name = 'LanternHandle'
flame = ball((LX, LY, LZ + 0.17), (0.018, 0.018, 0.04), WICK_OFF, 'Flame')
lamp_d = bpy.data.lights.new('LanternLight', 'POINT'); lamp_d.energy = 420; lamp_d.color = (1.0, 0.72, 0.4); lamp_d.shadow_soft_size = 0.12
lamp = bpy.data.objects.new('LanternLight', lamp_d); scene.collection.objects.link(lamp); lamp.location = (LX, LY, LZ + 0.22)
L_SCALE = 1.7
for ob in list(scene.objects):
    if ob.name.startswith(('Lantern', 'Flame', 'Torus')) and ob.type in ('MESH', 'LIGHT'):
        ob.location = Vector((LX, LY, LZ)) + (ob.location - Vector((LX, LY, LZ))) * L_SCALE
        if ob.type == 'MESH':
            ob.scale = ob.scale * L_SCALE
cyl((-0.3, 2.2, 0.22), 0.2, 0.44, WOOD, 24, 'Stool')
box((-1.0, BY - 0.09, 1.6), (0.42, 0.02, 0.56), mat('Calendar', '#f4ede0', rough=0.8), 0.004, 'Calendar')
box((-1.0, BY - 0.1, 1.72), (0.38, 0.01, 0.22), stripes('CalPrint', ['#1f8a3a', '#f4ede0', '#1f8a3a'], scale=3), 0, 'CalPic')
box((2.95 - 3.0 + 2.2, BY - 0.09, 1.45), (0.5, 0.02, 0.7), TRIM, 0.006, 'MirrorFrame')
box((2.95 - 3.0 + 2.2, BY - 0.1, 1.45), (0.42, 0.01, 0.62), mat('Mirror', '#c8d4dc', rough=0.05, metal=1.0), 0, 'Mirror')

# ── Camera + light ──────────────────────────────────────────────────────────
cd = bpy.data.cameras.new('Cam'); cd.lens = 30
cam = bpy.data.objects.new('Cam', cd); scene.collection.objects.link(cam); scene.camera = cam
cam.location = (3.6, -5.8, 3.9)
target = Vector((0.0, 1.1, 0.9))
cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
win_d = bpy.data.lights.new('WindowLight', 'AREA'); win_d.energy = 160; win_d.size = 1.2; win_d.color = (1.0, 0.7, 0.5)
win = bpy.data.objects.new('WindowLight', win_d); scene.collection.objects.link(win)
win.location = (-2.7, WY, WZ); win.rotation_euler = Vector((1, -0.1, -0.4)).to_track_quat('-Z', 'Y').to_euler()
door_d = bpy.data.lights.new('DoorLight', 'AREA'); door_d.energy = 90; door_d.size = 0.8; door_d.color = (1.0, 0.75, 0.5)
door_l = bpy.data.objects.new('DoorLight', door_d); scene.collection.objects.link(door_l)
door_l.location = (1.0, BY + 0.3, 1.2); door_l.rotation_euler = Vector((-0.2, -1, -0.2)).to_track_quat('-Z', 'Y').to_euler()
w = bpy.data.worlds.new('W'); w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (*lin('#6d7fa8'), 1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.22
scene.world = w

scene.render.engine = 'CYCLES'; scene.cycles.samples = 96; scene.cycles.use_denoising = True
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    scene.cycles.device = 'GPU'
except Exception:
    pass
scene.view_settings.view_transform = 'Standard'
scene.render.resolution_x, scene.render.resolution_y = 960, 600
scene.render.resolution_percentage = PERCENT
scene.render.image_settings.file_format = 'WEBP'
scene.render.image_settings.quality = 72
scene.render.film_transparent = True
scene.render.image_settings.color_mode = 'RGBA'

# ── Hotspots (tap targets) in % of the image ───────────────────────────────
bpy.context.view_layer.update()
def project(pts):
    xs, ys = [], []
    for p in pts:
        v = world_to_camera_view(scene, cam, Vector(p))
        xs.append(v.x * 100); ys.append((1 - v.y) * 100)
    return {'x0': round(min(xs), 1), 'y0': round(min(ys), 1), 'x1': round(max(xs), 1), 'y1': round(max(ys), 1)}
spots = {
    'door': project([(DX0 - 0.1, BY, 0), (DX1 + 0.1, BY, 0), (DX0 - 0.1, BY, DH + 0.1), (DX1 + 0.1, BY, DH + 0.1),
                     (DX0, BY - 0.95, 0), (DX0, BY - 0.95, DH)]),
    'lamp': project([(LX - 0.3, LY - 0.25, 0), (LX + 0.3, LY + 0.25, 0), (LX - 0.2, LY, LZ + 0.8), (LX + 0.2, LY, LZ + 0.8)]),
    'floor_woman': project([(0.05, 1.0, 0), (0.05, 1.0, 1.75)]),          # where her feet / head fall (to place the sprite)
}
json.dump(spots, open(os.path.join(OUT, 'hotspots.json'), 'w'), indent=1)
print('hotspots', spots)

ANGLES = {'open': -100, 'half': -45, 'closed': 0}
for lamp_on in (True, False):
    lamp.hide_render = not lamp_on
    win_d.energy = 160 if lamp_on else 90          # dusk: without the lantern the room goes dim
    door_d.energy = 90 if lamp_on else 60
    globe.data.materials[0] = GLOBE_ON if lamp_on else GLOBE_OFF
    flame.data.materials[0] = FLAME_ON if lamp_on else WICK_OFF
    for state, ang in ANGLES.items():
        hinge.rotation_euler = (0, 0, math.radians(ang))
        path = os.path.join(OUT, f"room_{state}_{'on' if lamp_on else 'off'}.webp")
        scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
        print('rendered', path, os.path.getsize(path) // 1024, 'KB')
print('done', OUT)
