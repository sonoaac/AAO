# Igbo direction scenes (12/07, user: "do the directions scene next"; words from the @welcometoearfigbo
# "Directions in Igbo" cards on the phone: aka nri right, aka ekpe left, ihu front, azụ back, elu up,
# okpuru under, akụkụ beside, ime inside, ezi outside; checked in Nkọwa okwu: "Gaa n'aka ekpe m" = go to
# my left, "Bọọlụ ha nọ n'okpuru oche ahụ" = their ball is under that chair, "Tinye … n'ime akpati" = put … in a box).
#
#   blender -b -P art/blender/igbo_places.py -- <out_dir> <percent> road|ball <json_path>
#
# road: a village crossroads seen from behind the walker (market ahead, a house on the left, the school on
#       the right, the road you came on behind). One picture (road.webp, 960 x 720); the walker (Ugo) and
#       Adaeze are sprites laid over it. The JSON holds the tap boxes per road, the walk paths (feet point +
#       sprite height in % per waypoint), the landmark tags and where Adaeze stands.
# ball: a veranda with a wooden chair (oche) and an open carved chest (akpati). ball_<spot>.webp for spot in
#       start / elu (on the chair) / okpuru (under) / akuku (beside) / ime (in the chest), 960 x 600, plus the
#       tap boxes and where Ugo stands.
# Helpers (materials, box, cyl, ball) come from igbo_room.py.
import sys, os, math, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
_argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
KIND = _argv[2] if len(_argv) > 2 else 'road'
JSON_PATH = os.path.abspath(_argv[3]) if len(_argv) > 3 else None
exec(open(os.path.join(HERE, 'igbo_room.py'), encoding='utf-8').read().split('# ── Materials')[0])
from bpy_extras.object_utils import world_to_camera_view   # noqa: E402  (also imported by the helpers)
random.seed(11)

def noisy(name, c1, c2, scale=3.0, rough=0.9, detail=6.0):
    """Two-colour ground (earth, grass, plaster) mixed by a noise texture."""
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = detail
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*lin(c1), 1); ramp.color_ramp.elements[1].color = (*lin(c2), 1)
    ramp.color_ramp.elements[0].position = 0.35; ramp.color_ramp.elements[1].position = 0.65
    nt.links.new(nz.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    MATS[name] = m
    return m

def cone(c, r1, r2, d, m, verts=24, rot=(0, 0, 0), name='Cone'):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=d, location=c, rotation=rot)
    ob = bpy.context.object; ob.name = name
    link(ob, m); [setattr(p, 'use_smooth', True) for p in ob.data.polygons]
    return ob

def plane(c, sx, sy, m, name='Plane'):
    bpy.ops.mesh.primitive_plane_add(size=1, location=c)
    ob = bpy.context.object; ob.name = name; ob.scale = (sx, sy, 1)
    bpy.ops.object.transform_apply(scale=True)
    return link(ob, m)

def daylight(sun_energy=3.2, sky='#a9c6e8', strength=0.8):
    sd = bpy.data.lights.new('Sun', 'SUN'); sd.energy = sun_energy; sd.angle = math.radians(6); sd.color = (1.0, 0.93, 0.82)
    sun = bpy.data.objects.new('Sun', sd); scene.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(50), math.radians(-25), math.radians(-35))
    w = bpy.data.worlds.new('W'); w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (*lin(sky), 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = strength
    scene.world = w

def setup_render(rx, ry, samples=64):
    scene.render.engine = 'CYCLES'; scene.cycles.samples = samples; scene.cycles.use_denoising = True
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
        for d in prefs.devices:
            d.use = True
        scene.cycles.device = 'GPU'
    except Exception:
        pass
    scene.view_settings.view_transform = 'Standard'
    scene.render.resolution_x, scene.render.resolution_y = rx, ry
    scene.render.resolution_percentage = PERCENT
    scene.render.image_settings.file_format = 'WEBP'
    scene.render.image_settings.quality = 74
    scene.render.image_settings.color_mode = 'RGB'
    scene.render.film_transparent = False

def camera(loc, target, lens):
    cd = bpy.data.cameras.new('Cam'); cd.lens = lens
    cam = bpy.data.objects.new('Cam', cd); scene.collection.objects.link(cam); scene.camera = cam
    cam.location = loc
    cam.rotation_euler = (Vector(target) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.view_layer.update()
    return cam

def pt(cam, p):
    v = world_to_camera_view(scene, cam, Vector(p))
    return round(v.x * 100, 2), round((1 - v.y) * 100, 2)

def boxpct(cam, pts):
    xs, ys = zip(*[pt(cam, p) for p in pts])
    return {'x0': round(max(0, min(xs)), 1), 'y0': round(max(0, min(ys)), 1),
            'x1': round(min(100, max(xs)), 1), 'y1': round(min(100, max(ys)), 1)}

def cuboid(x0, x1, y0, y1, z0, z1):
    return [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]

def figure_at(cam, x, y, h=1.75):
    """Feet point + sprite height (% of the image) for a person standing at (x, y)."""
    fx, fy = pt(cam, (x, y, 0)); _, hy = pt(cam, (x, y, h))
    return {'x': fx, 'y': fy, 'h': round(fy - hy, 2)}

# ── shared palette ───────────────────────────────────────────────────────────
TIN = mat('Tin', '#8e969c', rough=0.35, metal=0.7)
RUST = mat('TinRust', '#9a6a4a', rough=0.6, metal=0.3)
DARK = mat('DarkOpening', '#2a1d16', rough=0.9)
TRUNK = mat('Trunk', '#6b5238', rough=0.9)
LEAF = mat('Leaf', '#3f6e2e', rough=0.8)
LEAF2 = mat('Leaf2', '#5a8a35', rough=0.8)
FROND = mat('Frond', '#4c7a2c', rough=0.7)
YAM = noisy('Yam', '#6e4a2c', '#8a6040', scale=12)
CLOTHS = [mat('ClothR', '#c0272d', 0.7), mat('ClothY', '#e3b21f', 0.7), mat('ClothB', '#2b5aa8', 0.7), mat('ClothG', '#2e8b57', 0.7)]

def palm(x, y, h=6.0, lean=0.0):
    cone((x, y, h / 2), 0.2, 0.13, h, TRUNK, verts=10, rot=(0, lean, 0), name='PalmTrunk')
    top = (x + math.sin(lean) * h / 2, y, h)
    for k in range(9):
        a = k / 9 * math.tau + random.uniform(-0.2, 0.2)
        box((top[0] + math.cos(a) * 1.0, top[1] + math.sin(a) * 1.0, top[2] - 0.35), (2.3, 0.42, 0.03), FROND,
            bevel=0, name='Frond', rot=(0, math.radians(24 + random.uniform(-6, 8)), a))

def tree(x, y, s=1.0):
    cyl((x, y, 1.0 * s), 0.16 * s, 2.0 * s, TRUNK, verts=10, name='TreeTrunk')
    for (dx, dy, dz, r, m) in ((0, 0, 2.6, 1.35, LEAF), (0.8, 0.3, 2.3, 0.95, LEAF2), (-0.7, -0.2, 2.25, 1.0, LEAF), (0.1, 0.6, 3.2, 0.9, LEAF2)):
        ball((x + dx * s, y + dy * s, dz * s), (r * s, r * s, r * s * 0.9), m, name='Crown')

def yams(x, y, z, n=6):
    for i in range(n):
        ball((x + random.uniform(-0.35, 0.35), y + random.uniform(-0.2, 0.2), z + 0.06), (0.17, 0.07, 0.07), YAM, name='Yam').rotation_euler = (0, 0, random.uniform(0, 3))

out = {}

# ═════════════════════════════════════════════════════════════════════════════
if KIND == 'road':
    GRASS = noisy('Grass', '#6f8a3c', '#8f9a4a', scale=0.6, detail=8)
    LATERITE = noisy('Laterite', '#a9502c', '#c46a3c', scale=1.4, detail=10)
    VERGE = noisy('Verge', '#a98652', '#8f7a45', scale=2.0)
    MUD = noisy('MudBrick', '#b97a4a', '#a8693e', scale=8)
    CREAM = mat('SchoolWall', '#ece0c2', 0.85)
    BLUE = mat('SchoolBlue', '#2f5f9e', 0.6)
    GREEN_F = mat('FlagGreen', '#008751', 0.7)
    WHITE = mat('FlagWhite', '#f4f4f0', 0.7)
    WOODP = mat('Post', '#5c3d24', 0.8)

    plane((0, 6, 0), 90, 70, GRASS, name='Ground')
    W = 2.4
    plane((0, 5, 0.012), W, 34, LATERITE, name='RoadNS')               # behind you → market
    plane((0, 0, 0.014), 60, W, LATERITE, name='RoadEW')                # left ↔ right
    ball((0, 0, 0.0), (2.2, 2.2, 0.02), LATERITE, name='Junction')      # rounded corners of the crossing
    for sx in (-1, 1):                                                  # sandy verges along the roads
        plane((sx * (W / 2 + 0.35), 5, 0.006), 0.7, 34, VERGE, name='VergeNS')
        plane((0, sx * (W / 2 + 0.35), 0.007), 60, 0.7, VERGE, name='VergeEW')

    # ahead: Ahịa (the market): stalls with tin roofs, yams, cloth, umbrellas
    for i, (x, y) in enumerate(((-2.9, 8.6), (2.9, 9.0), (-3.1, 11.6), (3.0, 12.0), (-3.0, 14.6), (3.1, 15.0))):
        for px in (-0.85, 0.85):
            for py in (-0.6, 0.6):
                cyl((x + px, y + py, 1.05), 0.05, 2.1, WOODP, verts=8, name='StallPost')
        box((x, y, 2.15), (2.1, 1.6, 0.05), TIN if i % 2 else RUST, bevel=0, name='StallRoof', rot=(math.radians(7), 0, 0))
        box((x, y - 0.1, 0.8), (1.7, 0.9, 0.08), WOODP, name='StallTable')
        if i % 3 == 2:
            for k in range(3):
                box((x - 0.5 + k * 0.5, y - 0.1, 0.92), (0.42, 0.7, 0.14), CLOTHS[(i + k) % 4], bevel=0.01, name='Cloth')
        else:
            yams(x - 0.3, y - 0.1, 0.84); yams(x + 0.4, y - 0.1, 0.84)
    for (x, y, c) in ((0.0, 17.5, 0), (-1.6, 18.2, 1), (1.7, 18.0, 2)):   # umbrellas at the end of the road
        cyl((x, y, 1.2), 0.04, 2.4, WOODP, verts=8, name='UmbPole')
        cone((x, y, 2.45), 1.25, 0.05, 0.5, CLOTHS[c], verts=16, name='Umbrella')

    # left: Ụlọ (a home): mud-brick walls, tin roof, door, windows, stick fence
    hx, hy = -8.2, 4.6
    box((hx, hy, 1.3), (4.4, 3.2, 2.6), MUD, name='HouseWalls')
    for sy in (-1, 1):
        box((hx, hy + sy * 0.95, 2.85), (4.8, 2.05, 0.05), TIN, bevel=0, name='HouseRoof', rot=(sy * math.radians(-17), 0, 0))
    box((hx + 0.6, hy - 1.61, 1.0), (0.9, 0.04, 2.0), mat('HouseDoor', '#3d6e8c', 0.6), name='HouseDoor')
    for wx in (-1.3,):
        box((hx + wx, hy - 1.61, 1.5), (0.8, 0.04, 0.7), DARK, name='HouseWindow')
    for k in range(14):                                                 # fence along the road
        cyl((hx - 2.5 + k * 0.38, 2.0, 0.45), 0.035, 0.9, WOODP, verts=6, name='Fence')
    box((hx - 0.03, 2.0, 0.7), (5.0, 0.04, 0.05), WOODP, bevel=0, name='FenceRail')

    # right: Ụlọ akwụkwọ (the school): long cream block, blue band, doors, louvres, flag
    sx_, sy_ = 9.2, 5.0
    box((sx_, sy_, 1.5), (7.0, 3.0, 3.0), CREAM, name='SchoolWalls')
    box((sx_, sy_ - 1.51, 0.35), (7.0, 0.03, 0.7), BLUE, bevel=0, name='SchoolBand')
    box((sx_, sy_, 3.12), (7.6, 3.6, 0.22), TIN, bevel=0, name='SchoolRoof', rot=(math.radians(-5), 0, 0))
    for k in range(4):
        box((sx_ - 2.6 + k * 1.75, sy_ - 1.52, 1.2), (0.8, 0.04, 1.7) if k % 2 == 0 else (1.1, 0.04, 0.8), BLUE if k % 2 == 0 else DARK, name='SchoolOpening')
    cyl((sx_ - 4.4, 2.6, 2.4), 0.05, 4.8, WHITE, verts=8, name='FlagPole')
    for k, m in enumerate((GREEN_F, WHITE, GREEN_F)):                   # green-white-green
        box((sx_ - 4.4 + 0.25 + k * 0.33, 2.6, 4.45), (0.33, 0.02, 0.6), m, bevel=0, name='Flag')

    # trees and palms, kept off the roads and out of the landmarks
    for (x, y, h, l) in ((-4.6, 10.5, 6.5, 0.05), (5.2, 13.5, 7.0, -0.06), (-12.5, 9.0, 7.5, 0.0), (13.8, 10.5, 6.8, 0.04),
                         (-9.5, -2.5, 6.0, 0.08), (9.8, -2.2, 6.0, -0.05), (-14, 1.0, 6.5, 0.0)):
        palm(x, y, h, l)
    for (x, y, s) in ((-6.0, 14.0, 1.1), (7.0, 16.5, 1.2), (-11.0, 13.5, 1.3), (12.5, 1.0, 0.9)):
        tree(x, y, s)
    for k in range(16):                                                 # far tree line on the horizon
        tree(-30 + k * 4 + random.uniform(-1, 1), 30 + random.uniform(-2, 3), random.uniform(1.2, 1.7))

    daylight(3.4, '#b9d3ec', 0.9)
    cam = camera((0.0, -10.8, 6.6), (0.0, 3.2, 0.0), 30)
    setup_render(960, 720, 72)

    def road_pts(name):
        z0, z1 = 0.0, 1.4
        return {
            'right': cuboid(1.4, 7.5, -1.3, 1.3, z0, z1),
            'left': cuboid(-7.5, -1.4, -1.3, 1.3, z0, z1),
            'ahead': cuboid(-1.3, 1.3, 1.4, 16.0, z0, z1),
            'back': cuboid(-1.3, 1.3, -6.0, -1.6, z0, z1),
        }[name]
    START = (0.0, -1.0)
    ENDS = {'right': [(0.0, 0.0), (2.5, 0.0), (5.5, 0.0)], 'left': [(0.0, 0.0), (-2.5, 0.0), (-5.5, 0.0)],
            'ahead': [(0.0, 0.0), (0.0, 3.5), (0.0, 7.5)], 'back': [(0.0, -2.2), (0.0, -3.6)]}
    out = {
        'image': 'road.webp', 'w': 960, 'h': 720,
        'spots': {k: boxpct(cam, road_pts(k)) for k in ('right', 'left', 'ahead', 'back')},
        'walk': {k: [figure_at(cam, *START)] + [figure_at(cam, *p) for p in v] for k, v in ENDS.items()},
        'speaker': figure_at(cam, -2.1, -1.5),
        'tags': {'ahead': pt(cam, (0, 12.5, 3.6)), 'left': pt(cam, (hx, hy, 3.9)), 'right': pt(cam, (sx_, sy_, 4.0)),
                 'back': pt(cam, (0, -4.6, 0.0))},
    }
    scene.render.filepath = os.path.join(OUT, 'road.webp')
    bpy.ops.render.render(write_still=True)
    print('rendered road', os.path.getsize(scene.render.filepath) // 1024, 'KB')

# ═════════════════════════════════════════════════════════════════════════════
else:
    TERRAZZO = noisy('Terrazzo', '#cfc2a8', '#c4b498', scale=60, detail=2, rough=0.5)
    WALL_V = mat('VerandaWall', '#efd9b0', 0.85)
    BAND = mat('VerandaBand', '#9c3b2a', 0.8)
    WOODC = noisy('ChairWood', '#6a4226', '#7b4e2e', scale=30, rough=0.55)
    CHEST = noisy('ChestWood', '#4e2e1a', '#6a4024', scale=22, rough=0.5)
    INSIDE = mat('ChestInside', '#2c1a10', 0.9)
    BRASS_C = mat('ChestBrass', '#c9a227', 0.3, metal=0.9)
    BALLM = mat('Ball', '#d3262c', rough=0.3)
    POT = mat('Pot', '#a4532c', 0.8)

    plane((0.5, 0.5, 0), 12, 9, TERRAZZO, name='Floor')
    box((0.5, 2.3, 1.6), (12, 0.2, 3.2), WALL_V, bevel=0, name='Wall')
    box((0.5, 2.19, 0.35), (12, 0.02, 0.7), BAND, bevel=0, name='WallBand')
    box((-0.6, 2.18, 1.7), (1.3, 0.04, 1.0), mat('Window', '#2d3b45', 0.2), name='Window')
    for k in range(5):                                                  # louvre slats
        box((-0.6, 2.15, 1.3 + k * 0.2), (1.3, 0.06, 0.05), WOODC, bevel=0, rot=(math.radians(30), 0, 0), name='Louvre')

    # the chair (oche): seat 0.46 high, four legs, back rest with two slats
    CX, CY, SEAT = 0.2, 0.75, 0.46
    box((CX, CY, SEAT), (0.56, 0.52, 0.05), WOODC, name='Seat')
    for dx in (-0.24, 0.24):
        for dy in (-0.22, 0.22):
            box((CX + dx, CY + dy, SEAT / 2), (0.05, 0.05, SEAT), WOODC, bevel=0.005, name='Leg')
        box((CX + dx, CY + 0.23, SEAT + 0.45), (0.05, 0.05, 0.9), WOODC, bevel=0.005, name='BackPost')
    for z in (0.72, 0.86):
        box((CX, CY + 0.23, z), (0.5, 0.035, 0.08), WOODC, name='BackSlat')
    box((CX, CY + 0.23, SEAT + 0.9), (0.6, 0.05, 0.07), WOODC, name='BackTop')

    # the open chest (akpati): body, dark inside, lid hinged at the back and thrown open, brass corners
    KX, KY, KW, KD, KH = 2.15, 0.85, 0.95, 0.55, 0.48
    box((KX, KY, KH / 2), (KW, KD, KH), CHEST, name='ChestBody')
    box((KX, KY, KH - 0.01), (KW - 0.08, KD - 0.08, 0.02), INSIDE, bevel=0, name='ChestInside')  # reads as the hollow
    bpy.ops.object.empty_add(location=(KX, KY + KD / 2, KH)); hinge = bpy.context.object
    lid = box((KX, KY, KH + 0.03), (KW, KD, 0.06), CHEST, name='ChestLid')
    lid.parent = hinge; lid.matrix_parent_inverse = hinge.matrix_world.inverted()
    hinge.rotation_euler = (math.radians(-105), 0, 0)
    for dx in (-KW / 2, KW / 2):
        box((KX + dx, KY - KD / 2, KH / 2), (0.05, 0.05, KH + 0.02), BRASS_C, bevel=0.005, name='Brass')
    box((KX, KY - KD / 2 - 0.01, KH - 0.08), (0.1, 0.02, 0.12), BRASS_C, name='Lock')

    # a pot plant at the far right and a mat, for scale
    cone((3.6, 1.6, 0.22), 0.22, 0.28, 0.44, POT, verts=16, name='Pot')
    for k in range(7):
        a = k / 7 * math.tau
        box((3.6 + math.cos(a) * 0.18, 1.6 + math.sin(a) * 0.18, 0.75), (0.08, 0.02, 0.7), FROND, bevel=0,
            rot=(math.radians(18) * math.sin(a), math.radians(-18) * math.cos(a), a), name='PlantLeaf')

    R = 0.13
    POS = {'start': (-0.05, -0.45, R), 'elu': (CX, CY - 0.05, SEAT + 0.025 + R), 'okpuru': (CX, CY, R),
           'akuku': (CX + 0.78, CY - 0.25, R), 'ime': (KX, KY, KH - 0.05)}
    bl = ball(POS['start'], (R, R, R), BALLM, name='Ball')

    daylight(2.8, '#c8d8ea', 0.9)
    fill = bpy.data.lights.new('Fill', 'AREA'); fill.energy = 220; fill.size = 4
    fo = bpy.data.objects.new('Fill', fill); scene.collection.objects.link(fo); fo.location = (0.8, -3.5, 2.6)
    fo.rotation_euler = (Vector((0.8, 0.8, 0.3)) - fo.location).to_track_quat('-Z', 'Y').to_euler()
    cam = camera((0.6, -2.95, 1.6), (0.6, 0.75, 0.72), 32)
    setup_render(960, 600, 64)

    out = {
        'image': 'ball_{spot}.webp', 'w': 960, 'h': 600,
        'spots': {
            'elu': boxpct(cam, cuboid(CX - 0.3, CX + 0.3, CY - 0.28, CY + 0.28, SEAT, SEAT + 0.35)),
            'okpuru': boxpct(cam, cuboid(CX - 0.26, CX + 0.26, CY - 0.24, CY + 0.24, 0.0, SEAT - 0.04)),
            'akuku': boxpct(cam, cuboid(CX + 0.5, CX + 1.12, CY - 0.55, CY + 0.25, 0.0, 0.35)),
            'ime': boxpct(cam, cuboid(KX - KW / 2, KX + KW / 2, KY - KD / 2, KY + KD / 2, 0.0, KH + 0.05)),
        },
        'speaker': figure_at(cam, -1.15, 1.55),
    }
    e, u = out['spots']['elu'], out['spots']['okpuru']               # seat vs under: split where they overlap
    if e['y1'] > u['y0']:
        mid = round((e['y1'] + u['y0']) / 2, 1); e['y1'] = mid; u['y0'] = mid
    for spot, p in POS.items():
        bl.location = p
        scene.render.filepath = os.path.join(OUT, f'ball_{spot}.webp')
        bpy.ops.render.render(write_still=True)
        print('rendered', spot, os.path.getsize(scene.render.filepath) // 1024, 'KB')

if JSON_PATH:
    os.makedirs(os.path.dirname(JSON_PATH), exist_ok=True)
    json.dump(out, open(JSON_PATH, 'w'), indent=1)
print(json.dumps(out)[:600])
print('done', KIND)
