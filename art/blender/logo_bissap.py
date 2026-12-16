# 54ling logo idea (12/15, user: "put the bird on the bissap with flower coming out of it as logo"): the logo bird
# (logo_bird.py) perched on the rim of the bissap glass (ui_icons.py i_bissap), with a red hibiscus (the flower bissap
# is brewed from) growing up out of the drink. Same matte look + ink outline. CANDIDATE ONLY: the live logo stays until
# the user picks one.
#   blender -b -P art/blender/logo_bissap.py -- <out.png> [size=1024] [a|b|c]
#     a  bird on the left of the front rim, the hibiscus rising out of the drink on the right
#     b  like a, plus a closed hibiscus bud on a second stem (hidden behind the bird at this angle; not used)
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
VAR = args[2] if len(args) > 2 else 'a'

# the bird's builders, without logo_bird.py's own main()
_B = open(os.path.join(HERE, 'logo_bird.py'), encoding='utf-8').read()
_B = _B[_B.index("add, finish, mat = ui.add"):_B.index('def main():')]
G = {'ui': ui, 'bpy': bpy, 'math': math, 'Vector': Vector, 'Matrix': Matrix}
exec(_B, G)
add, finish, mat = ui.add, ui.finish, ui.mat

PETAL, PETAL_DARK, CORE, POLLEN, LEAF, STEM = '#e0193f', '#a80d2c', '#6a0820', '#ffcd1f', '#3fae3a', '#2f8a32'


def move(parts, scale=1.0, off=(0, 0, 0), rz=0.0):
    """Scale / turn / move a group of finished parts about the origin."""
    R = Matrix.Rotation(math.radians(rz), 3, 'Z')
    for o in parts:
        o.location = R @ (o.location * scale) + Vector(off)
        o.scale = o.scale * scale
        o.rotation_euler.z += math.radians(rz)


def glass():
    g = add('cone', loc=(0, 0, 0.1), radius1=0.54, radius2=0.66, depth=1.04, vertices=48)        # a short, wide glass
    finish(g, mat('#7a0f2e', 0.3), bevel=0.02)
    rim = add('torus', loc=(0, 0, 0.62), major_radius=0.64, minor_radius=0.035, major_segments=48, minor_segments=10)
    finish(rim, mat('#f6e1ea', 0.3), outline=0.02)
    hl = add('cube', loc=(-0.32, -0.52, 0.1), rot=(0, math.radians(-6), math.radians(-30)), scale=(0.035, 0.01, 0.36))
    finish(hl, mat('#c4486a', 0.4), smooth=False, outline=0)
    top = add('cylinder', loc=(0, 0, 0.6), radius=0.63, depth=0.04, vertices=48)
    finish(top, mat('#5c0a22', 0.3), outline=0)
    for x, y, z, r in ((-0.3, -0.2, 0.56, 12), (0.3, -0.25, 0.57, -18)):
        c = add('cube', loc=(x, y, z), rot=(math.radians(r), math.radians(r / 2), math.radians(r)), scale=(0.12, 0.12, 0.09))
        finish(c, mat('#e9f4fb', 0.25), smooth=False, bevel=0.03, outline=0.025)


def petal(c, a, r, face, tilt):
    """One wide, ruffled hibiscus petal from the centre c, pointing at angle a in the flower's plane."""
    o = add('uv_sphere', segments=28, ring_count=16, radius=1)
    for v in o.data.vertices:
        t = (v.co.x + 1) / 2                              # 0 at the centre .. 1 at the outer edge
        w = max(0.0, math.sin(math.pi * min(1, t * 0.9 + 0.1))) ** 0.55 * (0.25 + 0.75 * t)
        v.co.y *= w * 0.5                                # wide at the edge, narrow at the base
        v.co.z *= 0.05                                    # thin
        v.co.z += 0.025 * r * math.sin(v.co.y / max(r, 0.01) * 9) * t * t   # a soft wave at the edge
        v.co.x = t * r
        v.co.z += 0.12 * r * t * t                        # cupped upwards
    o.data.update()
    finish(o, mat(PETAL, 0.55), outline=0.025)
    base = Matrix.Rotation(math.radians(a), 4, 'Z')
    o.matrix_world = face @ base @ Matrix.Rotation(math.radians(tilt), 4, 'Y')
    o.location = c
    return o


def hibiscus(c, size, face_rx=70, face_rz=0):
    """A red hibiscus: five round petals, a dark-red throat, and the long yellow stamen column with pollen at its tip."""
    face = Matrix.Rotation(math.radians(face_rz), 4, 'Z') @ Matrix.Rotation(math.radians(face_rx), 4, 'X')
    c = Vector(c)
    for k in range(5):
        petal(c, 90 + k * 72 + 8, size, face, -12)
    n = (face @ Vector((0, 0, 1, 0))).to_3d().normalized()
    throat = add('uv_sphere', loc=c + n * 0.03 * size, radius=1, segments=20, ring_count=12, scale=(0.22 * size, 0.22 * size, 0.08 * size))
    throat.rotation_euler = face.to_euler()
    finish(throat, mat(CORE, 0.5), outline=0)
    for k in range(5):
        a = math.radians(90 + k * 72 + 8)
        q = face @ Vector((math.cos(a) * 0.2 * size, math.sin(a) * 0.2 * size, 0.04 * size, 0))
        st = add('uv_sphere', loc=c + q.to_3d(), radius=1, segments=12, ring_count=8, scale=(0.14 * size, 0.05 * size, 0.02 * size))
        st.rotation_euler = (face @ Matrix.Rotation(a, 4, 'Z')).to_euler()
        finish(st, mat(CORE, 0.5), outline=0)
    tip = c + n * 0.55 * size + Vector((0.75 * size, 0, -0.5 * size))   # the column arcs out and droops
    col = add('cylinder', radius=0.05 * size, depth=1, vertices=12)
    d = tip - c
    col.location = c + d / 2
    col.scale = (1, 1, d.length)
    col.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    finish(col, mat(PETAL_DARK, 0.5), outline=0.015)
    for k in range(9):                                    # the pollen knobs
        a = k * 2 * math.pi / 9
        p = tip + Vector((math.cos(a), 0, math.sin(a))) * 0.13 * size
        finish(add('uv_sphere', loc=p, radius=0.065 * size, segments=10, ring_count=6), mat(POLLEN, 0.5), outline=0.012)
    for k in range(5):                                    # five red dots at the very end (the stigma)
        a = k * 2 * math.pi / 5
        p = tip + n * 0.08 * size + Vector((math.cos(a), 0, math.sin(a))) * 0.05 * size
        finish(add('uv_sphere', loc=p, radius=0.03 * size, segments=8, ring_count=6), mat(PETAL, 0.5), outline=0.01)
    return n


def stem(a, b, r=0.05):
    a, b = Vector(a), Vector(b)
    pts = [a.lerp(b, t) + Vector((0.12 * math.sin(t * math.pi), 0, 0)) for t in (0, 0.33, 0.66, 1)]
    for p, q in zip(pts, pts[1:]):
        s = add('cylinder', radius=r, depth=1, vertices=12)
        d = q - p
        s.location = p + d / 2
        s.scale = (1, 1, d.length + 0.04)
        s.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        finish(s, mat(STEM, 0.5), outline=0.02)


def leaf(p, ang, ln=0.55, side=1):
    o = add('uv_sphere', segments=20, ring_count=12, radius=1)
    for v in o.data.vertices:
        t = (v.co.x + 1) / 2
        v.co.y *= 0.42 * max(0.0, math.sin(math.pi * t)) ** 0.8 + 0.02
        v.co.z *= 0.05
        v.co.x = t * ln
    o.data.update()
    o.rotation_euler = (math.radians(75), -math.radians(ang), 0)
    o.location = p
    finish(o, mat(LEAF, 0.5), outline=0.02)


def bird(scale, off, rz=0.0, folded=False):
    n0 = len(ui.PARTS)
    G['build']()
    parts = ui.PARTS[n0:]
    if folded:                                           # tuck the wings down along the body
        for o in parts:
            if abs(o.location.x) > 0.6 and o.location.z > -0.2 and o.rotation_euler.y != 0:
                o.rotation_euler.y *= 0.35
    move(parts, scale, off, rz)


def main():
    sc = ui.setup()
    sc.render.resolution_x = sc.render.resolution_y = SIZE
    S = 1.5                                               # the glass is the big shape of the badge
    n0 = len(ui.PARTS); glass(); move(ui.PARTS[n0:], S)
    top = 0.62 * S
    stem((0.42, 0.3, top - 0.05), (0.72, 0.45, top + 1.45))
    leaf((0.5, 0.36, top + 0.5), 20)
    leaf((0.62, 0.4, top + 0.95), 160, 0.48)
    hibiscus((0.78, 0.4, top + 1.55), 0.8, face_rx=66, face_rz=-16)
    if VAR == 'b':                                       # a closed bud on a second stem
        stem((0.25, 0.4, top - 0.05), (0.05, 0.55, top + 0.95), r=0.04)
        bud = add('uv_sphere', loc=(0.05, 0.55, top + 1.12), radius=1, segments=20, ring_count=12, scale=(0.13, 0.13, 0.24))
        finish(bud, mat(PETAL, 0.55), outline=0.02)
        for k in range(3):
            a = k * 2 * math.pi / 3
            sp = add('cone', loc=(0.05 + 0.08 * math.cos(a), 0.55 + 0.08 * math.sin(a), top + 0.98), radius1=0.06, depth=0.2, vertices=8)
            finish(sp, mat(LEAF, 0.5), outline=0.015)
    bird(0.62, (-0.5, -0.95, top + 0.6), rz=8)           # perched on the left of the front rim
    ui.VIEW['logo'] = (0, -0.1)
    ui.frame(sc, 'logo')
    bpy.ops.render.render()
    img = bpy.data.images['Render Result']
    sc.render.image_settings.file_format = 'PNG' if OUT.endswith('.png') else 'WEBP'
    img.save_render(OUT, scene=sc)
    print('logo', OUT)


main()
