# 54ling UI icons (12/14, user: "see if we can use blender for better ui too").
# Replaces the emoji / flat line icons in the UI chrome (top bar, stat tiles, nav, journey locks, chests) with
# matte 3D renders in the same look as the village art: soft top-left light, plum ink outline (#4a1233, the
# outline colour of the pink cards), transparent background, no glow.
#   blender -b -P art/blender/ui_icons.py -- <repo>/public/ui/icons [size=256] [name,name,...]
# Writes <name>.webp for each icon. Pieces are built from primitives; the outline is an inverted hull
# (Solidify, flipped normals, back-face-culled plum material).
import bpy, bmesh, sys, os, math
from mathutils import Vector

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(args[0] if args else 'ui_icons_out')
SIZE = int(args[1]) if len(args) > 1 else 256
ONLY = set(args[2].split(',')) if len(args) > 2 and args[2] != 'all' else None


def lin(hexs):
    h = hexs.lstrip('#')
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


INK = '#4a1233'
MATS = {}


def mat(hexs, rough=0.55, metal=0.0):
    key = (hexs, rough, metal)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new(f'm{len(MATS)}')
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(hexs), 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    MATS[key] = m
    return m


def ink():
    if 'ink' in MATS:
        return MATS['ink']
    m = bpy.data.materials.new('ink')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission')  # flat ink colour, strength 1 = no glow, just unlit
    e.inputs['Color'].default_value = (*lin(INK), 1)
    o = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(e.outputs[0], o.inputs[0])
    m.use_backface_culling = True
    MATS['ink'] = m
    return m


PARTS = []


def finish(o, m, smooth=True, bevel=0.0, outline=0.045):
    o.data.materials.clear()
    o.data.materials.append(m)
    o.data.materials.append(ink())
    if bevel:
        bv = o.modifiers.new('bev', 'BEVEL')
        bv.width, bv.segments, bv.limit_method = bevel, 4, 'ANGLE'
    if smooth:
        for p in o.data.polygons:
            p.use_smooth = True
    if outline:
        s = o.modifiers.new('ink', 'SOLIDIFY')
        s.thickness, s.offset, s.use_flip_normals, s.material_offset = outline, 1.0, True, 1
        s.use_rim = False
    PARTS.append(o)
    return o


def add(kind, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), **kw):
    getattr(bpy.ops.mesh, f'primitive_{kind}_add')(location=loc, rotation=rot, **kw)
    o = bpy.context.object
    o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    return o


def prism(points, depth, loc=(0, 0, 0), rot=(math.pi / 2, 0, 0)):
    """Flat polygon (x, y points) extruded by depth, stood up facing the camera (y = depth axis)."""
    me = bpy.data.meshes.new('prism')
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, -depth / 2)) for x, y in points]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [g for g in r['geom'] if isinstance(g, bmesh.types.BMVert)]:
        v.co.z += depth
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new('prism', me)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler = loc, rot
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    return o


# ── icons ────────────────────────────────────────────────────────────────────────────────────────────────────
def star_pts(r1=1.0, r2=0.45, n=5):
    return [((r1 if i % 2 == 0 else r2) * math.sin(i * math.pi / n), (r1 if i % 2 == 0 else r2) * math.cos(i * math.pi / n)) for i in range(2 * n)]


def i_star():
    finish(prism(star_pts(), 0.42), mat('#ffc83d', 0.4, 0.25), smooth=False, bevel=0.12)


def flame_obj(h, w):
    """Teardrop: a sphere whose radius follows a flame profile from bottom (t=0) to the tip (t=1)."""
    o = add('uv_sphere', segments=32, ring_count=24, radius=1)
    for v in o.data.vertices:
        t = (v.co.z + 1) / 2
        r = math.hypot(v.co.x, v.co.y)
        nx, ny = (v.co.x / r, v.co.y / r) if r > 1e-5 else (0, 0)
        prof = math.sin(math.pi * t) ** 0.7 * (1 - t) ** 0.55 * 1.5
        v.co.x = nx * prof * w + 0.35 * w * t ** 3
        v.co.y = ny * prof * w * 0.75
        v.co.z = t * h * 2.2
    return o


def i_flame():
    finish(flame_obj(1.0, 0.85), mat('#ff7a1a', 0.5))
    inner = flame_obj(0.5, 0.5)
    inner.location = (0.08, -0.55, 0.04)
    finish(inner, mat('#ffd23f', 0.5), outline=0)


def i_book():
    finish(add('cube', loc=(0, 0, -0.18), scale=(1.0, 0.75, 0.12)), mat('#2bb3a3'), smooth=False, bevel=0.05)
    finish(add('cube', loc=(0.04, 0, 0), scale=(0.92, 0.68, 0.1)), mat('#fff8ec', 0.7), smooth=False, bevel=0.02, outline=0.03)
    finish(add('cube', loc=(0.06, 0, 0.16), scale=(0.98, 0.72, 0.1)), mat('#e0218a'), smooth=False, bevel=0.05)
    finish(add('cube', loc=(-0.88, 0, 0.16), scale=(0.1, 0.72, 0.11)), mat('#a3125f'), smooth=False, bevel=0.03, outline=0)


def i_lock():
    finish(add('cube', loc=(0, 0, -0.3), scale=(0.75, 0.32, 0.6)), mat('#ffc83d', 0.4, 0.3), smooth=False, bevel=0.14)
    t = add('torus', loc=(0, 0, 0.3), rot=(math.pi / 2, 0, 0), major_radius=0.48, minor_radius=0.12, major_segments=40, minor_segments=14)
    bpy.ops.object.mode_set(mode='EDIT')
    bm = bmesh.from_edit_mesh(t.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.02], context='VERTS')
    bmesh.update_edit_mesh(t.data)
    bpy.ops.object.mode_set(mode='OBJECT')
    finish(t, mat('#b9a7b0', 0.35, 0.6))
    for x in (-0.48, 0.48):
        finish(add('cylinder', loc=(x, 0, 0.12), radius=0.12, depth=0.4, vertices=20), mat('#b9a7b0', 0.35, 0.6))
    finish(add('cylinder', loc=(0, -0.33, -0.22), rot=(math.pi / 2, 0, 0), radius=0.13, depth=0.05, vertices=24), mat(INK), outline=0)
    finish(add('cube', loc=(0, -0.33, -0.42), scale=(0.06, 0.03, 0.16)), mat(INK), outline=0)


def i_target():
    for r, c, y in ((1.0, '#e0218a', 0), (0.72, '#fff8ec', -0.03), (0.46, '#e0218a', -0.06), (0.2, '#fff8ec', -0.09)):
        finish(add('cylinder', loc=(0, y, 0), rot=(math.pi / 2, 0, 0), radius=r, depth=0.16, vertices=48), mat(c), bevel=0.03, outline=0.045 if r == 1.0 else 0)
    a = add('cylinder', loc=(0.45, -0.6, 0.45), rot=(math.radians(-50), math.radians(40), 0), radius=0.05, depth=1.3, vertices=12)
    finish(a, mat('#7a4a2a'), outline=0.03)
    h = add('cone', loc=(0.05, -0.2, 0.05), rot=(math.radians(-50) + math.pi, math.radians(40), 0), radius1=0.13, depth=0.3, vertices=16)
    finish(h, mat('#b9a7b0', 0.35, 0.6), outline=0.03)


def i_chest():
    finish(add('cube', loc=(0, 0, -0.25), scale=(1.0, 0.62, 0.5)), mat('#a8642e'), smooth=False, bevel=0.06)
    pts = [(-0.62 * 0.8 * math.sin(math.pi * i / 24), 0.62 * math.cos(math.pi * i / 24)) for i in range(25)]
    lid = prism(pts, 2.0, loc=(0, 0, 0.25), rot=(0, math.pi / 2, 0))
    finish(lid, mat('#c27a3c'), smooth=False, bevel=0.05)
    for x in (-0.62, 0.62):
        finish(add('cube', loc=(x, 0, -0.25), scale=(0.1, 0.66, 0.5)), mat('#ffc83d', 0.4, 0.3), smooth=False, bevel=0.03, outline=0.03)
    finish(add('cube', loc=(0, -0.64, 0.02), scale=(0.16, 0.05, 0.2)), mat('#ffc83d', 0.4, 0.3), smooth=False, bevel=0.03, outline=0.03)


def i_hut():
    finish(add('cylinder', loc=(0, 0, -0.35), radius=0.85, depth=0.9, vertices=40), mat('#d98a4e'), bevel=0.04)
    finish(add('cone', loc=(0, 0, 0.45), radius1=1.15, depth=0.95, vertices=40), mat('#e8b84a', 0.8), bevel=0.04)
    finish(add('cube', loc=(0, -0.82, -0.45), scale=(0.24, 0.06, 0.36)), mat('#5a2a14'), smooth=False, bevel=0.03, outline=0.03)


def i_person():
    finish(add('uv_sphere', loc=(0, 0, 0.42), radius=0.5, segments=32, ring_count=20), mat('#8a5232'))
    b = add('uv_sphere', loc=(0, 0, -0.6), radius=1, segments=32, ring_count=20, scale=(0.85, 0.6, 0.62))
    bpy.ops.object.mode_set(mode='EDIT')
    bm = bmesh.from_edit_mesh(b.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.15], context='VERTS')
    bmesh.update_edit_mesh(b.data)
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.fill_holes(sides=0)
    bpy.ops.object.mode_set(mode='OBJECT')
    finish(b, mat('#e0218a'))


def i_coin():
    finish(add('cylinder', rot=(math.pi / 2, 0, 0), radius=1.0, depth=0.24, vertices=56), mat('#ffc83d', 0.38, 0.35), bevel=0.06)
    finish(prism(star_pts(0.5, 0.22), 0.1, loc=(0, -0.14, 0)), mat('#ffdf7a', 0.38, 0.35), smooth=False, bevel=0.03, outline=0.02)


def heart_pts(n=60):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x, y = 16 * math.sin(t) ** 3 / 17, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17
        if abs(x) < 0.16 and y > 0.1:
            continue  # skip the sharp dip between the lobes (the bevel folds there)
        pts.append((x, y))
    return pts


def i_heart():
    finish(prism(heart_pts(), 0.5), mat('#ff4f8b', 0.45), smooth=False, bevel=0.12)


def i_africa():
    """Mainland + Madagascar, traced from public/world.geojson (africa_outline.json, 12/14)."""
    import json
    for k, raw in enumerate(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'africa_outline.json')))):
        n = len(raw)
        pts = [tuple(sum(raw[(i + d) % n][j] for d in (-2, -1, 0, 1, 2)) / 5 for j in (0, 1)) for i in range(n)]  # smoothed
        pts = pts[::-1] if sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)) < 0 else pts
        finish(prism(pts, 0.16), mat('#3aa35a', 0.55), smooth=False, bevel=0.04, outline=0.035)


def i_bissap():
    """Zobo / bissap: a glass of burgundy hibiscus drink with ice, a hibiscus flower and a straw (12/15, the
    "Buy me a drink" button)."""
    g = add('cone', loc=(0, 0, -0.1), radius1=0.5, radius2=0.66, depth=1.5, vertices=48)
    finish(g, mat('#7a0f2e', 0.3), bevel=0.02)  # glass full of burgundy bissap (matte, no transparency)
    rim = add('torus', loc=(0, 0, 0.62), major_radius=0.64, minor_radius=0.035, major_segments=48, minor_segments=10)
    finish(rim, mat('#f6e1ea', 0.3), outline=0.02)  # the glass lip
    hl = add('cube', loc=(-0.3, -0.5, -0.05), rot=(0, math.radians(-6), math.radians(-30)), scale=(0.035, 0.01, 0.55))
    finish(hl, mat('#c4486a', 0.4), smooth=False, outline=0)  # soft shine on the glass, not a glow
    top = add('cylinder', loc=(0, 0, 0.6), radius=0.63, depth=0.04, vertices=48)
    finish(top, mat('#5c0a22', 0.3), outline=0)
    for x, y, z, r in ((-0.22, -0.12, 0.56, 12), (0.18, 0.1, 0.57, -18), (0.05, -0.3, 0.55, 30)):
        c = add('cube', loc=(x, y, z), rot=(math.radians(r), math.radians(r / 2), math.radians(r)), scale=(0.13, 0.13, 0.1))
        finish(c, mat('#e9f4fb', 0.25), smooth=False, bevel=0.03, outline=0.025)
    s = add('cylinder', loc=(0.25, 0.05, 0.85), rot=(0, math.radians(16), 0), radius=0.055, depth=1.0, vertices=16)
    finish(s, mat('#ffffff', 0.5), outline=0.025)
    for k in range(5):  # hibiscus on the rim, front left
        a = 2 * math.pi * k / 5
        pt = add('uv_sphere', loc=(-0.48 + 0.17 * math.cos(a), -0.5, 0.62 + 0.17 * math.sin(a)), radius=1, segments=16, ring_count=10,
                 scale=(0.16, 0.05, 0.12), rot=(0, -a, 0))
        finish(pt, mat('#d8143f', 0.5), outline=0.02)
    finish(add('uv_sphere', loc=(-0.48, -0.56, 0.62), radius=0.06, segments=12, ring_count=8), mat('#ffd23f', 0.5), outline=0.015)


ICONS = {'star': i_star, 'flame': i_flame, 'book': i_book, 'lock': i_lock, 'target': i_target, 'chest': i_chest,
         'hut': i_hut, 'person': i_person, 'coin': i_coin, 'heart': i_heart, 'africa': i_africa, 'bissap': i_bissap}


# ── scene ────────────────────────────────────────────────────────────────────────────────────────────────────
def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear()
    PARTS.clear()
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE'
    sc.render.film_transparent = True
    sc.render.image_settings.file_format = 'WEBP'
    sc.render.image_settings.color_mode = 'RGBA'
    sc.render.image_settings.quality = 92
    sc.view_settings.view_transform = 'Standard'
    sc.render.resolution_x = sc.render.resolution_y = SIZE
    w = bpy.data.worlds.new('w')
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (*lin('#fbe3ef'), 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.45
    sc.world = w
    for name, energy, loc, size in (('key', 900, (-4, -5, 7), 7), ('fill', 220, (5, -4, 2), 8), ('top', 200, (0, 2, 8), 6)):
        L = bpy.data.objects.new(name, bpy.data.lights.new(name, 'AREA'))
        L.data.energy, L.data.size = energy, size
        L.location = loc
        L.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        sc.collection.objects.link(L)
    return sc


VIEW = {'bissap': (0, -0.3), 'africa': (0, -0.25), 'book': (25, -1.1), 'chest': (-18, -0.55), 'flame': (0, -0.2), 'hut': (0, -0.5)}  # (turn degrees, camera tilt)


def frame(sc, name):
    turn, tilt = VIEW.get(name, (0, -0.42))
    for o in PARTS:
        rz = __import__('mathutils').Matrix.Rotation(math.radians(turn), 3, 'Z')
        o.location = rz @ o.location
        o.rotation_euler.z += math.radians(turn)
        o.data.update()
    bpy.context.view_layer.update()
    d = Vector((0.0, 1.0, tilt)).normalized()  # camera looks along d: from the front, a little above
    pts = [o.matrix_world @ Vector(c) for o in PARTS for c in o.bound_box]
    ctr = sum(pts, Vector()) / len(pts)
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
    sc.collection.objects.link(cam)
    cam.data.type = 'ORTHO'
    cam.location = ctr - d * 12
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    bpy.context.view_layer.update()
    inv = cam.matrix_world.inverted()
    loc = [inv @ p for p in pts]
    xs, ys = [p.x for p in loc], [p.y for p in loc]
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    span = max(max(xs) - min(xs), max(ys) - min(ys)) * 1.12
    cam.data.ortho_scale = span
    cam.data.shift_x, cam.data.shift_y = cx / span, cy / span
    sc.camera = cam


if __name__ == '__main__' and not os.environ.get('UI_ICONS_LIB'):
    os.makedirs(OUT, exist_ok=True)
    for name, build in ICONS.items():
        if ONLY and name not in ONLY:
            continue
        sc = setup()
        build()
        frame(sc, name)
        sc.render.filepath = os.path.join(OUT, f'{name}.webp')
        bpy.ops.render.render(write_still=True)
        print('icon', name)
