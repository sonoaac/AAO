# 54ling logo idea 2 (12/15, user: "use current logo bird as is, paste it on the front of the glass as a sticker, the
# bouncy drink we have of bissap, with a beautiful pink hibiscus flower"). The drawn logo (public/Afroslang.png), cut out
# as a die-cut sticker with a white border (art/ui_renders/logo_sticker.png), wrapped round the front of the bissap glass
# (ui_icons.py i_bissap look: burgundy drink, ice, straw), and a pink hibiscus growing up out of the drink.
# CANDIDATE ONLY: the live logo stays until the user picks it.
#   blender -b -P art/blender/logo_sticker.py -- <out.png> [size=1024]
import bpy, os, sys, math, importlib.util
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ['UI_ICONS_LIB'] = '1'
spec = importlib.util.spec_from_file_location('ui', os.path.join(HERE, 'ui_icons.py'))
ui = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ui)
args = sys.argv[sys.argv.index('--') + 1:]
OUT = os.path.abspath(args[0])
SIZE = int(args[1]) if len(args) > 1 else 1024
STICKER = os.path.join(HERE, '..', 'ui_renders', 'logo_sticker.png')
add, finish, mat = ui.add, ui.finish, ui.mat

# the hibiscus / stem / leaf builders from logo_bissap.py
_S = open(os.path.join(HERE, 'logo_bissap.py'), encoding='utf-8').read()
exec(_S[_S.index('def petal('):_S.index('def bird(')], globals())
# pink hibiscus: soft pink petals, a deep magenta throat, a pink column with yellow pollen
PETAL, PETAL_DARK, CORE, POLLEN, LEAF, STEM = '#f57fb3', '#d0397e', '#a3155c', '#ffd23f', '#3fae3a', '#2f8a32'

def petal(c, a, r, face, tilt):
    """A round, slightly cupped hibiscus petal: narrow at the base, a full round edge, a soft wave."""
    o = add('uv_sphere', segments=36, ring_count=20, radius=1)
    for v in o.data.vertices:
        t = (v.co.x + 1) / 2
        w = max(0.0, 1 - ((t - 0.62) / 0.62) ** 2) ** 0.5            # a round paddle, widest near the edge
        v.co.y *= w * 0.5
        v.co.z *= 0.045
        v.co.x = t * r
        v.co.z += 0.04 * r * t * t + 0.025 * r * math.sin(v.co.y / max(r, 0.01) * 10) * t ** 3
    o.data.update()
    finish(o, mat(PETAL, 0.55), outline=0.02)
    o.matrix_world = face @ Matrix.Rotation(math.radians(a), 4, 'Z') @ Matrix.Rotation(math.radians(tilt * 0.3), 4, 'Y')   # open wide
    o.location = c
    return o


def leaf(p, ang, ln=0.4, side=1):
    o = add('uv_sphere', segments=32, ring_count=16, radius=1)
    for v in o.data.vertices:
        t = (v.co.x + 1) / 2
        v.co.y *= 0.36 * max(0.0, math.sin(math.pi * t)) ** 0.8 + 0.02
        v.co.z *= 0.04
        v.co.z += 0.05 * ln * math.sin(math.pi * t)                  # a gentle arch
        v.co.x = t * ln
    o.data.update()
    o.rotation_euler = (math.radians(75), -math.radians(ang), 0)
    o.location = p
    finish(o, mat(LEAF, 0.5), outline=0.018)


R0, R1, Z0, Z1 = 0.54, 0.68, -0.5, 0.64          # the glass: bottom radius, top radius, bottom z, top z


def r_at(z):
    return R0 + (R1 - R0) * (z - Z0) / (Z1 - Z0)


def glass():
    g = add('cone', loc=(0, 0, (Z0 + Z1) / 2), radius1=R0, radius2=R1, depth=Z1 - Z0, vertices=64)
    finish(g, mat('#7a0f2e', 0.3), bevel=0.02)
    rim = add('torus', loc=(0, 0, Z1), major_radius=R1 - 0.02, minor_radius=0.035, major_segments=64, minor_segments=10)
    finish(rim, mat('#f6e1ea', 0.3), outline=0.02)
    top = add('cylinder', loc=(0, 0, Z1 - 0.02), radius=R1 - 0.03, depth=0.04, vertices=64)
    finish(top, mat('#5c0a22', 0.3), outline=0)
    a = math.radians(-58)                                                     # a soft shine on the left side, off the sticker
    hl = add('cube', loc=(math.sin(a) * 0.62, -math.cos(a) * 0.62, 0.08), rot=(0, 0, a), scale=(0.03, 0.01, 0.42))
    finish(hl, mat('#c4486a', 0.4), smooth=False, outline=0)
    for x, y, z, r in ((-0.3, -0.25, Z1 - 0.05, 12), (0.05, -0.38, Z1 - 0.04, -18), (-0.38, 0.15, Z1 - 0.05, 30)):
        c = add('cube', loc=(x, y, z), rot=(math.radians(r), math.radians(r / 2), math.radians(r)), scale=(0.12, 0.12, 0.09))
        finish(c, mat('#e9f4fb', 0.25), smooth=False, bevel=0.03, outline=0.025)
    s = add('cylinder', loc=(-0.3, 0.15, Z1 + 0.32), rot=(0, math.radians(-18), 0), radius=0.05, depth=0.95, vertices=16)
    finish(s, mat('#ffffff', 0.5), outline=0.025)                            # the straw


def sticker(h=0.98, zc=0.05):
    """The logo sticker, curved round the front of the glass (front = -y), 0.01 off the surface."""
    img = bpy.data.images.load(os.path.abspath(STICKER))
    w = h * img.size[0] / img.size[1]
    span = w / r_at(zc)                                                       # the arc angle the sticker covers
    nu, nv = 40, 24
    verts, faces, uvs = [], [], []
    for j in range(nv + 1):
        z = zc - h / 2 + h * j / nv
        r = r_at(z) + 0.012
        for i in range(nu + 1):
            a = -span / 2 + span * i / nu
            verts.append((r * math.sin(a), -r * math.cos(a), z))
            uvs.append((i / nu, j / nv))
    for j in range(nv):
        for i in range(nu):
            k = j * (nu + 1) + i
            faces.append((k, k + 1, k + nu + 2, k + nu + 1))
    me = bpy.data.meshes.new('Sticker')
    me.from_pydata(verts, [], faces)
    uvl = me.uv_layers.new()
    for poly in me.polygons:
        for li in poly.loop_indices:
            uvl.data[li].uv = uvs[me.loops[li].vertex_index]
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new('Sticker', me)
    bpy.context.collection.objects.link(o)
    m = bpy.data.materials.new('StickerMat'); m.use_nodes = True
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img; tex.interpolation = 'Cubic'
    nt.links.new(tex.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(tex.outputs['Alpha'], b.inputs['Alpha'])
    b.inputs['Roughness'].default_value = 0.45
    try:
        m.surface_render_method = 'DITHERED'
    except Exception:
        m.blend_method = 'HASHED'
    o.data.materials.append(m)
    ui.PARTS.append(o)


def main():
    sc = ui.setup()
    sc.render.resolution_x = sc.render.resolution_y = SIZE
    glass()
    sticker()
    top = Z1
    stem((0.3, 0.2, top - 0.05), (0.42, 0.3, top + 0.95))                    # the big flower, rising out of the drink
    leaf((0.36, 0.25, top + 0.3), 25, 0.36)
    leaf((0.4, 0.28, top + 0.58), 150, 0.32)
    fc = Vector((0.46, 0.28, top + 1.05))
    n = hibiscus(fc, 0.5, face_rx=64, face_rz=-12)
    eye = add('uv_sphere', loc=fc + n * 0.075, radius=1, segments=24, ring_count=12, scale=(0.17, 0.17, 0.015))
    eye.rotation_euler = (Matrix.Rotation(math.radians(-12), 4, 'Z') @ Matrix.Rotation(math.radians(64), 4, 'X')).to_euler()
    finish(eye, mat(CORE, 0.5), outline=0)                                   # the deep magenta eye of the flower
    for k in range(5):                                                       # veins running out from the eye
        a = math.radians(90 + k * 72 + 8)
        f = Matrix.Rotation(math.radians(-12), 4, 'Z') @ Matrix.Rotation(math.radians(64), 4, 'X')
        q = (f @ Vector((math.cos(a) * 0.17, math.sin(a) * 0.17, 0, 0))).to_3d()
        v = add('uv_sphere', loc=fc + n * 0.074 + q, radius=1, segments=12, ring_count=8, scale=(0.11, 0.018, 0.01))
        v.rotation_euler = (f @ Matrix.Rotation(a, 4, 'Z')).to_euler()
        finish(v, mat(PETAL_DARK, 0.5), outline=0)
    stem((0.1, 0.35, top - 0.05), (-0.05, 0.45, top + 0.55), r=0.04)          # a closed bud on a second stem, behind
    bud = add('uv_sphere', loc=(-0.07, 0.45, top + 0.7), radius=1, segments=20, ring_count=12, scale=(0.1, 0.1, 0.19))
    finish(bud, mat(PETAL, 0.55), outline=0.02)
    for k in range(3):
        a = k * 2 * math.pi / 3
        sp = add('cone', loc=(-0.07 + 0.06 * math.cos(a), 0.45 + 0.06 * math.sin(a), top + 0.58), radius1=0.05, depth=0.16, vertices=8)
        finish(sp, mat(LEAF, 0.5), outline=0.015)
    ui.VIEW['logo'] = (0, -0.16)
    ui.frame(sc, 'logo')
    bpy.ops.render.render()
    img = bpy.data.images['Render Result']
    sc.render.image_settings.file_format = 'PNG' if OUT.endswith('.png') else 'WEBP'
    img.save_render(OUT, scene=sc)
    print('logo', OUT)


main()
