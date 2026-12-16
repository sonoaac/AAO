# 54ling logo bird in 3D (12/14, user: "see if we can get logo too"). A Blender build of public/Afroslang.png:
# black bird with a red headband + yellow dot, big eyes with yellow rims, open yellow beak + red tongue,
# green feather tufts on the cheeks, a red bead necklace, wings spread with green tips. Same matte look +
# inverted-hull ink outline as the UI icons. CANDIDATE ONLY: the live logo stays until the user says yes.
#   blender -b -P art/blender/logo_bird.py -- <out.webp> [size=768] [front|three]
import bpy, os, sys, math, importlib.util
from mathutils import Vector, Matrix

os.environ['UI_ICONS_LIB'] = '1'
spec = importlib.util.spec_from_file_location('ui', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ui_icons.py'))
ui = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ui)

args = sys.argv[sys.argv.index('--') + 1:]
OUT = os.path.abspath(args[0])
SIZE = int(args[1]) if len(args) > 1 else 768
POSE = args[2] if len(args) > 2 else 'front'
add, finish, mat = ui.add, ui.finish, ui.mat
ui.INK = '#140a10'

BLACK, RED, YEL, GRN, WHITE = '#231a1f', '#e3262f', '#ffcd1f', '#3fae3a', '#fbf6ee'
OL = 0.035


def ell(loc, scale, col, rot=(0, 0, 0), rough=0.5, outline=OL, seg=32):
    o = add('uv_sphere', loc=loc, rot=rot, scale=scale, segments=seg, ring_count=seg // 2 + 2)
    return finish(o, mat(col, rough), outline=outline)


def feather(base, length, width, angle, tilt, col, y=0.0, outline=OL):
    """A pointed feather: an ellipsoid stretched along its length and pinched to a point at the tip."""
    o = add('uv_sphere', segments=24, ring_count=14, radius=1)
    for v in o.data.vertices:
        t = (v.co.x + 1) / 2  # 0 base .. 1 tip
        v.co.y *= 0.35
        v.co.z *= (1 - t ** 1.6) * 1.0 + 0.04
        v.co.x = t * length
        v.co.z *= width
        v.co.y *= width
    o.data.update()
    o.rotation_euler = (0, -math.radians(angle), math.radians(tilt))
    o.location = (base[0], base[1] + y, base[2])
    return finish(o, mat(col, 0.5), outline=outline)


def build():
    # head + body
    ell((0, 0, 0.55), (1.18, 0.92, 1.05), BLACK)
    body = add('uv_sphere', loc=(0, 0.1, -0.55), segments=32, ring_count=18, radius=1)
    for v in body.data.vertices:
        if v.co.z < 0:
            v.co.x *= 1 + v.co.z * 0.55  # taper to a pointed chest
            v.co.y *= 1 + v.co.z * 0.4
            v.co.z *= 1.2
    body.data.update()
    body.scale = (0.72, 0.55, 0.55)
    finish(body, mat(BLACK, 0.5), outline=OL)
    # wings: fans of black feathers with green tips
    for side in (-1, 1):
        for k, (ang, ln) in enumerate(((42, 1.5), (22, 1.5), (2, 1.35), (-20, 1.1))):
            a = ang if side > 0 else 180 - ang
            base = (side * 0.7, 0.25 + 0.02 * k, 0.1 - 0.1 * k)
            feather(base, ln, 0.36, a, 0, BLACK)
            tip = (base[0] + side * math.cos(math.radians(ang)) * ln * 0.62, base[1] - 0.06, base[2] + math.sin(math.radians(ang)) * ln * 0.62)
            if True:
                feather(tip, ln * 0.38, 0.12, a, 0, GRN, outline=0.02)
    # cheek tufts (green) + red streaks on the sides
    for side in (-1, 1):
        for k, (ang, ln, z) in enumerate(((25, 0.55, 0.45), (0, 0.5, 0.25), (-25, 0.45, 0.05))):
            a = ang if side > 0 else 180 - ang
            feather((side * 0.82, -0.25, z), ln, 0.16, a, 0, GRN, outline=0.02)
        feather((side * 0.7, -0.45, -0.25), 0.4, 0.1, -70 if side > 0 else 250, 0, RED, outline=0.02)
    # headband + spiky crest
    band = add('torus', loc=(0, 0.02, 1.16), rot=(math.radians(-8), 0, 0), major_radius=0.92, minor_radius=0.2, major_segments=48, minor_segments=16)
    band.scale = (1.08, 0.92, 1.0)
    finish(band, mat(RED, 0.45), outline=OL)
    for k, (x, h, lean) in enumerate(((-0.55, 0.45, -35), (-0.2, 0.6, -10), (0.2, 0.62, 12), (0.55, 0.45, 35))):
        c = add('cone', loc=(x, 0.1, 1.3 + h / 2), rot=(0, math.radians(lean), 0), radius1=0.2, depth=h, vertices=16)
        finish(c, mat(RED, 0.45), outline=OL)
    ell((0, -0.95, 1.1), (0.1, 0.05, 0.1), YEL, outline=0.015)
    # eyes: big, white, yellow rim, large pupils looking a little up
    for side in (-1, 1):
        x = side * 0.42
        rim = add('torus', loc=(x, -0.8, 0.72), rot=(math.radians(90), 0, 0), major_radius=0.35, minor_radius=0.045, major_segments=40, minor_segments=12)
        finish(rim, mat(YEL, 0.45), outline=0.02)
        ell((x, -0.8, 0.72), (0.34, 0.16, 0.36), WHITE, rough=0.35, outline=0.02)
        ell((x + side * 0.02, -0.93, 0.74), (0.2, 0.08, 0.22), '#120c10', rough=0.3, outline=0)
        ell((x + side * 0.08, -1.0, 0.84), (0.06, 0.03, 0.06), WHITE, rough=0.2, outline=0)
    # open beak: red mouth, yellow lower jaw, big yellow upper beak hooking down over it
    ell((0, -0.97, 0.06), (0.34, 0.12, 0.22), '#b3151f', rough=0.5, outline=0.02)
    ell((0, -1.0, 0.0), (0.22, 0.08, 0.09), '#ff5a6a', rough=0.5, outline=0)
    jaw = add('torus', loc=(0, -0.97, 0.16), rot=(math.radians(90), 0, 0), major_radius=0.34, minor_radius=0.09, major_segments=40, minor_segments=12)
    import bmesh
    bpy.context.view_layer.objects.active = jaw
    bpy.ops.object.mode_set(mode='EDIT')
    bm = bmesh.from_edit_mesh(jaw.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 0.02], context='VERTS')
    bmesh.update_edit_mesh(jaw.data)
    bpy.ops.object.mode_set(mode='OBJECT')
    finish(jaw, mat(YEL, 0.4), outline=0.025)  # U-shaped lower jaw = a smile
    up = add('cone', loc=(0, -1.08, 0.36), rot=(math.radians(125), 0, 0), radius1=0.36, depth=0.62, vertices=32)
    up.scale = (1.0, 0.8, 1.0)
    finish(up, mat(YEL, 0.4), outline=0.025)
    # bead necklace (front arc)
    for k in range(7):
        a = math.radians(-60 + k * 20)
        x, y = 0.74 * math.sin(a), -0.62 * math.cos(a) - 0.1
        z = -0.46 - 0.12 * math.cos(a)
        b = add('cube', loc=(x, y, z), rot=(0, 0, a), scale=(0.1, 0.11, 0.12))
        finish(b, mat(RED, 0.4), smooth=False, bevel=0.07, outline=0.025)


def main():
    sc = ui.setup()
    sc.render.resolution_x = sc.render.resolution_y = SIZE
    build()
    if POSE == 'three':
        for o in ui.PARTS:
            rz = Matrix.Rotation(math.radians(-22), 3, 'Z')
            o.location = rz @ o.location
            o.rotation_euler.z += math.radians(-22)
    ui.VIEW['logo'] = (0, -0.12)
    ui.frame(sc, 'logo')
    bpy.ops.render.render()
    img = bpy.data.images['Render Result']
    sc.render.image_settings.file_format = 'PNG' if OUT.endswith('.png') else 'WEBP'
    img.save_render(OUT, scene=sc)
    print('logo', OUT)


main()
