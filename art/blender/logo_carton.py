# 54ling logo idea (12/16, user): a white juice carton like the user's reference picture (beveled box, folded top
# seams, a round straw hole, a white bendy straw) in the same matte look + ink outline as the bissap cup. "54" is on
# the carton: 54 drinks the bissap, the straw bends over and pours it into "ling", and "ling" turns bissap red.
# CANDIDATE ONLY: the live logo (logo_glass) and the drawn bird (public/Afroslang.png) stay until the user picks one.
#   blender -b -P art/blender/logo_carton.py -- <out.png> [width=1600]
# Parts are kept separate (Juice_Carton, Carton_Top, Straw) so the carton and straw colours can change on their own.
import bpy, os, sys, math, importlib.util
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ['UI_ICONS_LIB'] = '1'
spec = importlib.util.spec_from_file_location('ui', os.path.join(HERE, 'ui_icons.py'))
ui = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ui)
add, finish, mat = ui.add, ui.finish, ui.mat

args = sys.argv[sys.argv.index('--') + 1:]
OUT = os.path.abspath(args[0])
WIDTH = int(args[1]) if len(args) > 1 else 1600
FONT = 'C:/Windows/Fonts/comicbd.ttf'      # the site font (Comic Sans), bold

CARTON, SEAM, STRAW, BISSAP, BISSAP_DARK, INK54 = '#f7f5f2', '#e4e0da', '#ffffff', '#e0193f', '#a80d2c', '#5c0a22'
TILT = math.radians(8)                     # the carton leans a little, like the reference


def text(body, size, loc, m, extrude=0.08, outline=0.025, name='Text'):
    """Comic Sans text standing up facing the camera (-y), converted to a mesh so it gets the ink outline."""
    bpy.ops.object.text_add(location=loc, rotation=(math.pi / 2, 0, 0))
    o = bpy.context.object
    o.name = name
    o.data.body = body
    o.data.font = bpy.data.fonts.load(FONT, check_existing=True)
    o.data.size = size
    o.data.extrude = extrude
    o.data.bevel_depth = 0.012
    o.data.align_x = 'LEFT'
    bpy.ops.object.convert(target='MESH')
    return finish(o, m, smooth=False, outline=outline)


def smooth(pts, n):
    """Catmull-Rom through the points (n steps per span)."""
    pts = [Vector(p) for p in pts]
    ext = [pts[0] * 2 - pts[1]] + pts + [pts[-1] * 2 - pts[-2]]
    out = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for k in range(n):
            t = k / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(pts[-1])
    return out


def tube(points, r, m, name, outline=0.02, taper=None):
    """A round tube along a smooth path (the straw, the pour)."""
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = r
    cu.bevel_resolution = 6
    cu.use_fill_caps = True
    pts = smooth(points, 14)
    sp = cu.splines.new('POLY')
    sp.points.add(len(pts) - 1)
    rad = smooth([Vector((t, 0, 0)) for t in taper], 14) if taper else None
    for k, (pt, p) in enumerate(zip(sp.points, pts)):
        pt.co = (p.x, p.y, p.z, 1)
        if rad:
            pt.radius = rad[k].x
    o = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.convert(target='MESH')
    o = bpy.context.object
    return finish(o, m, outline=outline)


def carton(c, w=0.9, d=0.62, h=1.85):
    """Juice_Carton (the body) + Carton_Top (the flat sealed top with the folded triangle ears) + the straw hole."""
    body = add('cube', loc=(c.x, c.y, c.z + h / 2), scale=(w / 2, d / 2, h / 2))
    body.name = 'Juice_Carton'
    finish(body, mat(CARTON, 0.35), smooth=False, bevel=0.03, outline=0.03)
    top = add('cube', loc=(c.x, c.y, c.z + h + 0.03), scale=(w / 2 + 0.01, d / 2 + 0.01, 0.035))
    top.name = 'Carton_Top'
    finish(top, mat(SEAM, 0.4), smooth=False, bevel=0.012, outline=0.022)
    fin = add('cube', loc=(c.x, c.y, c.z + h + 0.09), scale=(w / 2, 0.015, 0.03))   # the sealed seam across the top
    finish(fin, mat(SEAM, 0.4), smooth=False, bevel=0.008, outline=0.018)
    for sx in (-1, 1):                                                              # the folded triangle ears
        x = c.x + sx * (w / 2 + 0.005)
        ear = ui.prism([(-d / 2, 0), (d / 2, 0), (0, -0.2)], 0.02, loc=(x, c.y, c.z + h - 0.01), rot=(math.pi / 2, 0, math.pi / 2))
        ear.name = 'Carton_Ear'
        finish(ear, mat(SEAM, 0.4), smooth=False, outline=0.015)
    global RING
    ring = RING = add('torus', loc=(c.x + 0.18, c.y + 0.05, c.z + h + 0.07), major_radius=0.07, minor_radius=0.02, major_segments=24, minor_segments=8)
    finish(ring, mat(SEAM, 0.4), outline=0.012)
    # the bendy seam lines down the front edges, like a real carton
    for sx in (-1, 1):
        ln = add('cube', loc=(c.x + sx * (w / 2 - 0.08), c.y - d / 2 - 0.004, c.z + h * 0.5), scale=(0.006, 0.004, h * 0.46))
        finish(ln, mat(SEAM, 0.5), smooth=False, outline=0)
    return Vector((c.x + 0.18, c.y + 0.05, c.z + h + 0.07))


def lean(parts, pivot, ang):
    """Tilt a group about the y axis through pivot (the carton leans right, like the reference)."""
    from mathutils import Matrix
    R = Matrix.Rotation(-ang, 4, 'Y')
    T = Matrix.Translation(pivot) @ R @ Matrix.Translation(-pivot)
    for o in parts:
        o.matrix_world = T @ o.matrix_world


def main():
    sc = ui.setup()
    sc.render.resolution_x, sc.render.resolution_y = WIDTH, int(WIDTH * 0.62)
    # the carton with "54" printed on its front
    base = Vector((-1.25, 0, 0))
    n0 = len(ui.PARTS)
    hole = carton(base)
    t54 = text('54', 0.78, (base.x - 0.37, base.y - 0.33, 0.55), mat(INK54, 0.45), extrude=0.03, outline=0.018, name='Print_54')
    carton_parts = ui.PARTS[n0:]
    lean(carton_parts, Vector((base.x, 0, 0)), TILT)
    bpy.context.view_layer.update()
    hole = RING.matrix_world @ (sum((Vector(c) for c in RING.bound_box), Vector()) / 8)
    # "ling", filled with bissap red
    lx = -0.45
    ling = text('ling', 1.55, (lx, 0, 0.0), mat(BISSAP, 0.5), extrude=0.14, outline=0.03, name='Ling')
    # the straw: up out of the hole (leaning with the carton), the ribbed elbow, then over and down above the "l"
    lean_dir = Vector((math.sin(TILT), 0, math.cos(TILT)))
    up = hole + lean_dir * 0.6
    elbow = up + Vector((0.16, 0, 0.16))
    lv = [ling.matrix_world @ v.co for v in ling.data.vertices]
    lvl = [v for v in lv if v.x < lx + 0.45]                                        # the "l" (first letter)
    ltop = Vector(((min(v.x for v in lvl) + max(v.x for v in lvl)) / 2, 0, max(v.z for v in lvl) - 0.03))
    tip = Vector((ltop.x, 0, up.z + 0.05))
    over = Vector(((elbow.x + tip.x) / 2, 0, up.z + 0.32))
    tube([hole - lean_dir * 0.12, up, elbow, over, tip], 0.045, mat(STRAW, 0.3), 'Straw', outline=0.02)
    for k in range(4):                                                              # the ribs of the bendy elbow
        p = up.lerp(elbow, 0.1 + k * 0.27)
        rib = add('torus', loc=tuple(p), rot=(0, math.radians(-25), 0), major_radius=0.052, minor_radius=0.012, major_segments=16, minor_segments=6)
        finish(rib, mat(STRAW, 0.3), outline=0.01)
    # the bissap pouring out of the straw tip down into the "l"
    tube([tip + Vector((0, 0, -0.02)), tip.lerp(ltop, 0.5), ltop + Vector((0, 0, 0.02))],
         0.038, mat(BISSAP, 0.4), 'Pour', outline=0.016, taper=[0.8, 0.95, 1.15])
    splash = add('uv_sphere', loc=tuple(ltop + Vector((0, 0, 0.02))), radius=1, segments=16, ring_count=8, scale=(0.1, 0.06, 0.05))
    finish(splash, mat(BISSAP, 0.4), outline=0.015)
    ui.VIEW['carton'] = (0, -0.06)
    ui.frame(sc, 'carton')
    cam = sc.camera
    inv = cam.matrix_world.inverted()
    loc = [inv @ (o.matrix_world @ Vector(c)) for o in ui.PARTS for c in o.bound_box]
    xs, ys = [p.x for p in loc], [p.y for p in loc]
    asp = sc.render.resolution_x / sc.render.resolution_y
    span = max(max(xs) - min(xs), (max(ys) - min(ys)) * asp) * 1.08
    cam.data.ortho_scale = span
    cam.data.shift_x = (max(xs) + min(xs)) / 2 / span
    cam.data.shift_y = (max(ys) + min(ys)) / 2 / span
    bpy.ops.render.render()
    img = bpy.data.images['Render Result']
    sc.render.image_settings.file_format = 'PNG' if OUT.endswith('.png') else 'WEBP'
    img.save_render(OUT, scene=sc)
    try:                                                                            # trim to the logo's own edges
        from PIL import Image
        im = Image.open(OUT); bb = im.getchannel('A').getbbox(); pad = 24
        im.crop((max(bb[0] - pad, 0), max(bb[1] - pad, 0), min(bb[2] + pad, im.width), min(bb[3] + pad, im.height))).save(OUT)
    except ImportError:
        pass
    print('logo', OUT)


main()
