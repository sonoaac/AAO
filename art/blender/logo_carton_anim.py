# 54ling loading-screen logo (12/16, user): logo_carton.py's carton made of SEE-THROUGH GLASS with bissap inside, the
# drawn bird sticker (art/ui_renders/logo_sticker.png) on the front under "54", animated: the bissap level drops as it
# runs up the bendy straw, pours into "ling", and "ling" fills bissap red from the bottom up. "54" and "ling" keep the
# look of logo_carton.py (the last frame = the still logo). For the APK / site loading screen.
#   blender -b -P art/blender/logo_carton_anim.py -- <frames_dir> [width=640] [frames=72] [pour|spin] [spin_frames=28] [label.json]
# pour = the pour (frames f_0001..), spin = after the pour, the empty carton turns round to its back, where the
# INGREDIENTS label is (art/blender/carton_label.py; one-sided, so from the front it can't be seen through the glass);
# spin frames are f_<NF+1>.. and label.json gets the label's box in the last frame (shares of the picture) for the zoom.
# Frames are transparent PNGs; art/blender/frames_to_webp.py packs them into one looping animated WebP.
import bpy, os, sys, math
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(args[0])
WIDTH = int(args[1]) if len(args) > 1 else 640
NF = int(args[2]) if len(args) > 2 else 72
NI = 24          # 12/16 user: the intro: "54" falls out of the juice box onto LING (squash + bounce), then the pour
MODE = args[3] if len(args) > 3 else 'pour'
NS = int(args[4]) if len(args) > 4 else 28
LABEL_JSON = args[5] if len(args) > 5 else ''
os.makedirs(OUTD, exist_ok=True)

# logo_carton.py's builders without its main(): carton, text, tube, smooth, lean, colours
_S = open(os.path.join(HERE, 'logo_carton.py'), encoding='utf-8').read()
_S = _S[:_S.index('\ndef main():')]
_S = _S.replace("OUT = os.path.abspath(args[0])\nWIDTH = int(args[1]) if len(args) > 1 else 1600", "OUT = ''\nWIDTH = 0")
G = {'__file__': os.path.join(HERE, 'logo_carton.py'), '__name__': 'logo_carton'}
exec(compile(_S, os.path.join(HERE, 'logo_carton.py'), 'exec'), G)
ui, add, finish, mat, text, smooth, lean, carton = G['ui'], G['add'], G['finish'], G['mat'], G['text'], G['smooth'], G['lean'], G['carton']
lin = ui.lin
BISSAP, INK54, STRAW, TILT = G['BISSAP'], G['INK54'], G['STRAW'], G['TILT']
WINE = '#9a1236'                                   # the bissap in the glass (same as the bissap-cup logo)
EMPTY = '#ffffff'                                  # "LING" before it fills: white, like the logo's 54
LOGO_RED = '#b00020'                               # 12/16 user: the texts look like the header logo (54 white, LING red, black ink + drop shadow)


def key(obj, path, frame, value, index=-1):
    """Set + keyframe a value (smooth ease)."""
    if index >= 0:
        getattr(obj, path)[index] = value
    else:
        setattr(obj, path, value)
    obj.keyframe_insert(path, frame=frame, index=index)


def glass_mat(name, hexs, alpha, rough=0.08):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(hexs), 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Alpha'].default_value = alpha
    for k in ('Coat Weight', 'Clearcoat'):
        if k in b.inputs:
            b.inputs[k].default_value = 0.6
    try:
        m.surface_render_method = 'BLENDED'
    except AttributeError:
        m.blend_method = 'BLEND'
    m.use_backface_culling = True
    return m


def set_mat(o, m):
    o.data.materials[0] = m


def fill_mat(level_frames):
    """'ling': pale glass below nothing, bissap red below a rising world-z level (keyframed)."""
    m = bpy.data.materials.new('LingFill')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.5
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    lvl = nt.nodes.new('ShaderNodeValue'); lvl.name = 'Level'
    lt = nt.nodes.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    mix.inputs['A'].default_value = (*lin(EMPTY), 1)
    mix.inputs['B'].default_value = (*lin(LOGO_RED), 1)
    nt.links.new(geo.outputs['Position'], sep.inputs[0])
    nt.links.new(sep.outputs['Z'], lt.inputs[0])
    nt.links.new(lvl.outputs[0], lt.inputs[1])
    nt.links.new(lt.outputs[0], mix.inputs['Factor'])
    nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
    for f, v in level_frames:
        lvl.outputs[0].default_value = v
        lvl.outputs[0].keyframe_insert('default_value', frame=f)
    return m


def flow(points, r, m, name):
    """A tube kept as a curve, so its length can grow (bevel_factor_start / end keyframes)."""
    pts = smooth(points, 14)
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = r
    cu.bevel_resolution = 5
    cu.use_fill_caps = True
    cu.bevel_factor_mapping_start = cu.bevel_factor_mapping_end = 'SPLINE'
    sp = cu.splines.new('POLY')
    sp.points.add(len(pts) - 1)
    for pt, p in zip(sp.points, pts):
        pt.co = (p.x, p.y, p.z, 1)
    o = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(o)
    cu.materials.append(m)
    return o                      # not in ui.PARTS: frame() only handles meshes


def black_ink():
    m = bpy.data.materials.new('ink_black')
    m.use_backface_culling = True             # the inverted-hull outline only shows round the edges (as ui_icons ink)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = (0, 0, 0, 1)
    o = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(e.outputs[0], o.inputs[0])
    return m


def logo_text(body, size, loc, m, name, outline=0.03, spacing=1.06, shadow=0.055, tilt=0.0):
    """Text in the header logo's look (.lp-brand): Comic Sans bold, wide letter spacing, a thick BLACK outline and a
    black drop shadow down and to the right (the CSS text-shadow), as a child so it follows every move and squash."""
    # tilt = degrees, turned about the view axis round the text's bottom-left corner (CSS rotate + origin 0% 100%)
    bpy.ops.object.text_add(location=loc, rotation=(math.pi / 2, math.radians(tilt), 0))
    o = bpy.context.object
    o.name = name
    o.data.body = body
    o.data.font = bpy.data.fonts.load(G['FONT'], check_existing=True)
    o.data.size = size
    o.data.space_character = spacing
    o.data.extrude = 0.03
    o.data.bevel_depth = 0.012
    o.data.align_x = 'LEFT'
    bpy.ops.object.convert(target='MESH')
    finish(o, m, smooth=False, outline=outline)
    blk = black_ink()
    o.data.materials[1] = blk
    sh = o.copy()
    sh.data = o.data.copy()
    sh.name = name + '_Shadow'
    sh.data.materials[0] = blk
    sh.data.materials[1] = blk
    bpy.context.scene.collection.objects.link(sh)
    sh.parent = o
    sh.matrix_parent_inverse.identity()
    sh.location, sh.rotation_euler, sh.scale = (shadow, -shadow, -0.09), (0, 0, 0), (1, 1, 1)   # local: x right, y up, -z = away from the camera (behind; +z put it IN FRONT)
    return o


def sticker(c, w, rot=0.0, file='logo_sticker.png', back=False):
    """A picture stuck on the carton: the bird sticker on the front (facing -y), or the label on the back (+y)."""
    img = bpy.data.images.load(os.path.join(HERE, '..', 'ui_renders', file))
    h = w * img.size[1] / img.size[0]
    bpy.ops.mesh.primitive_plane_add(size=1, location=c, rotation=(math.pi / 2, rot, math.pi if back else 0))
    o = bpy.context.object
    o.scale = (w, h, 1)
    bpy.ops.object.transform_apply(scale=True)
    m = bpy.data.materials.new('Sticker')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = img
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
    b.inputs['Roughness'].default_value = 0.45
    try:
        m.surface_render_method = 'BLENDED'
    except AttributeError:
        m.blend_method = 'BLEND'
    m.use_backface_culling = True
    o.data.materials.append(m)
    ui.PARTS.append(o)
    return o


def main():
    sc = ui.setup()
    sc.render.resolution_x, sc.render.resolution_y = WIDTH, WIDTH
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGBA'
    sc.frame_start, sc.frame_end, sc.render.fps = 1, NF, 24
    F = lambda t: max(1, round(t * NF))                       # time 0..1 -> frame
    t_straw, t_pour, t_full, t_stop = F(0.12), F(0.3), F(0.78), F(0.86)

    # ── the glass carton with bissap inside, the bird sticker under "54" ─────────────────────
    base = Vector((-1.25, 0, 0))
    w, d, h = 0.9, 0.62, 1.85
    n0 = len(ui.PARTS)
    hole = carton(base, w, d, h)
    RING = G['RING']
    glass = glass_mat('Glass', '#f7fbfd', 0.12, 0.04)
    frost = glass_mat('Frost', '#eef2f5', 0.55, 0.3)
    for o in ui.PARTS[n0:]:
        if o.name.startswith('Juice_Carton'):
            set_mat(o, glass)
        elif o.data.materials and o.data.materials[0] is not None and o.name != 'Cube':
            set_mat(o, frost)
    # the bissap: origin at the bottom so scaling z drops the level
    bpy.ops.mesh.primitive_cube_add(size=1, location=(base.x, base.y, 0.05))
    liq = bpy.context.object
    liq.name = 'Bissap_Inside'
    for v in liq.data.vertices:
        v.co.z += 0.5
    liq.scale = (w - 0.1, d - 0.1, h - 0.12)
    bpy.ops.object.transform_apply(scale=True)
    finish(liq, mat(WINE, 0.25), smooth=False, bevel=0.03, outline=0)
    top = add('cube', loc=(base.x, base.y, 0.05 + h - 0.12), scale=((w - 0.1) / 2, (d - 0.1) / 2, 0.01))
    finish(top, mat('#7a0f2e', 0.3), smooth=False, outline=0)
    # "54" higher on the front, the bird sticker under it (texts keep their look)
    # 12/16 user: tilted like the header logo (.lp-brand-54: rotate(-14deg) about its bottom-left, 1.12x the LING size)
    logo_text('54', 0.84, (base.x - 0.34, base.y - 0.33, 0.9), mat('#ffffff', 0.5), 'Print_54', outline=0.022, shadow=0.04, tilt=-14 - math.degrees(TILT))   # the carton's own lean takes 8 deg off, so 14 on screen
    sticker(Vector((base.x, base.y - d / 2 - 0.02, 0.55)), 0.7)
    label = sticker(Vector((base.x, base.y + d / 2 + 0.02, 0.95)), 0.74, file='carton_label.png', back=True)
    carton_parts = ui.PARTS[n0:]
    lean(carton_parts, Vector((base.x, 0, 0)), TILT)
    bpy.context.view_layer.update()
    hole = RING.matrix_world @ (sum((Vector(c) for c in RING.bound_box), Vector()) / 8)
    # the level drops while it pours (the top disc rides the level)
    EMPTY_K = 0.025                       # 12/16 check: drunk EMPTY (it was 0.2: a fifth of the bissap stayed in)
    for f, s in ((1, 1.0), (t_pour, 0.97), (t_full, EMPTY_K), (NF, EMPTY_K)):
        key(liq, 'scale', f, s, 2)
    lv0 = top.location.copy()
    drop = (h - 0.12) * (1 - EMPTY_K)
    axis = (liq.matrix_world.to_3x3() @ Vector((0, 0, 1))).normalized()        # the carton's own up (it leans)
    lean_dir = Vector((math.sin(TILT), 0, math.cos(TILT)))
    for f, k in ((1, 0.0), (t_pour, 0.03), (t_full, 1.0), (NF, 1.0)):
        top.location = lv0 - axis * drop * k
        top.keyframe_insert('location', frame=f)

    # ── "ling": pale glass that fills red from the bottom ────────────────────────────────────
    lx = -0.45
    ling = logo_text('LING', 1.3, (lx, 0, 0.0), mat(LOGO_RED, 0.5), 'Ling', outline=0.032, shadow=0.07)
    lv = [ling.matrix_world @ v.co for v in ling.data.vertices]
    zmin, zmax = min(v.z for v in lv), max(v.z for v in lv)
    # the pour lands on the top of the I (the 54 sits over the L, like the header logo): the tops of the letters,
    # split where there is a gap in x; the 2nd group is the I
    tops = sorted(v.x for v in lv if v.z > zmax - 0.2)
    groups, cur = [], [tops[0]]
    for x in tops[1:]:
        if x - cur[-1] > 0.05:
            groups.append(cur); cur = []
        cur.append(x)
    groups.append(cur)
    gi = groups[1] if len(groups) > 1 else groups[0]
    ltop = Vector(((gi[0] + gi[-1]) / 2, 0, zmax - 0.03))
    ling.data.materials[0] = fill_mat([(1, zmin - 0.05), (t_pour + 4, zmin - 0.05), (t_full, zmax + 0.05), (NF, zmax + 0.05)])

    # ── the straw (clear, so the bissap shows rising inside) and the pour ────────────────────
    up = hole + lean_dir * 0.6
    elbow = up + Vector((0.16, 0, 0.16))
    tip = Vector((ltop.x, 0, up.z + 0.05))
    over = Vector(((elbow.x + tip.x) / 2, 0, up.z + 0.32))
    path = [hole - lean_dir * 0.12, up, elbow, over, tip]
    n1 = len(ui.PARTS)
    G['tube'](path, 0.045, glass_mat('Straw', STRAW, 0.45, 0.15), 'Straw', outline=0.02)
    for k in range(4):                                                              # the ribs of the bendy elbow
        p = up.lerp(elbow, 0.1 + k * 0.27)
        rib = add('torus', loc=tuple(p), rot=(0, math.radians(-25), 0), major_radius=0.052, minor_radius=0.012, major_segments=16, minor_segments=6)
        finish(rib, glass_mat('Rib', STRAW, 0.55, 0.15), outline=0.01)
    straw_parts = ui.PARTS[n1:]
    red = mat(BISSAP, 0.4)
    inside = flow(path, 0.03, red, 'StrawBissap')
    pour = flow([tip + Vector((0, 0, -0.02)), tip.lerp(ltop, 0.5), ltop + Vector((0, 0, 0.02))], 0.036, red, 'Pour')
    for f, e in ((1, 0.0), (t_straw, 0.0), (t_pour, 1.0), (NF, 1.0)):
        inside.data.bevel_factor_end = e; inside.data.keyframe_insert('bevel_factor_end', frame=f)
    for f, s in ((1, 0.0), (t_full, 0.0), (t_stop, 1.0), (NF, 1.0)):                # the straw empties last
        inside.data.bevel_factor_start = s; inside.data.keyframe_insert('bevel_factor_start', frame=f)
    for f, e in ((1, 0.0), (t_pour, 0.0), (t_pour + 5, 1.0), (NF, 1.0)):
        pour.data.bevel_factor_end = e; pour.data.keyframe_insert('bevel_factor_end', frame=f)
    for f, s in ((1, 0.0), (t_stop, 0.0), (t_stop + 5, 1.0), (NF, 1.0)):
        pour.data.bevel_factor_start = s; pour.data.keyframe_insert('bevel_factor_start', frame=f)
    splash = add('uv_sphere', loc=tuple(ltop + Vector((0, 0, 0.02))), radius=1, segments=16, ring_count=8, scale=(0.1, 0.06, 0.05))
    bpy.ops.object.transform_apply(scale=True)
    finish(splash, red, outline=0.015)
    for f, s in ((1, 0.01), (t_pour + 4, 0.01), (t_pour + 8, 1.15), (t_pour + 12, 1.0), (t_stop + 4, 1.0), (t_stop + 8, 0.01), (NF, 0.01)):
        splash.scale = (s, s, s); splash.keyframe_insert('scale', frame=f)

    # frame on the finished logo (same framing as the still)
    ui.VIEW['carton'] = (0, -0.06)
    ui.frame(sc, 'carton')
    cam = sc.camera
    inv = cam.matrix_world.inverted()
    loc = [inv @ (o.matrix_world @ Vector(c)) for o in ui.PARTS if o.type == 'MESH' for c in o.bound_box]
    # 12/16 check: also fit the carton turned half round (the spin), or its straw ran off the left edge; pour and spin
    # frames must share this framing, so it is done in both modes
    cc = sum((o.matrix_world.translation for o in ui.PARTS if o.name.startswith('Juice_Carton')), Vector())
    for o in ui.PARTS[n0:]:
        if o.type == 'MESH' and not o.name.startswith(('Ling', 'Print_54')):
            for c in o.bound_box:
                w_ = o.matrix_world @ Vector(c)
                loc.append(inv @ Vector((2 * cc.x - w_.x, 2 * cc.y - w_.y, w_.z)))
    xs, ys = [p.x for p in loc], [p.y for p in loc]
    span = max(max(xs) - min(xs), max(ys) - min(ys)) * 1.08
    cam.data.ortho_scale = span
    cam.data.shift_x = (max(xs) + min(xs)) / 2 / span
    cam.data.shift_y = (max(ys) + min(ys)) / 2 / span
    # ── 12/16: the intro. Everything above moves NI frames later; "54" drops in first ────────
    def all_fcurves():
        for a in bpy.data.actions:
            if getattr(a, 'layers', None):
                for L in a.layers:
                    for st in L.strips:
                        for cb in st.channelbags:
                            yield from cb.fcurves
            elif hasattr(a, 'fcurves'):
                yield from a.fcurves
    for fc in all_fcurves():
        for kp in fc.keyframe_points:
            kp.co.x += NI; kp.handle_left.x += NI; kp.handle_right.x += NI
        fc.update()
    END = NF + NI
    sc.frame_start, sc.frame_end = 1, END
    p54 = bpy.data.objects['Print_54']
    L0, S0 = p54.location.copy(), p54.scale.copy()
    xax = (p54.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized()
    w54 = max(v.co.x for v in p54.data.vertices) - min(v.co.x for v in p54.data.vertices)
    # 12/16 user: "54 is to be on the juice box on start, it falls out on top of LING as the logo texts is": 54 sits
    # on the box, crouches, hops off in an arc and lands on top of LING like the header lockup (.lp-brand: 54 up-left,
    # tilted, its "4" over the start of LING), squash + bounce; it stays there (the pour lands on the I, not the L).
    cos14 = math.cos(math.radians(14))
    T = Vector((lx + 0.62 - w54 * cos14, L0.y, zmax + 0.22))   # "54" stands in front of LING and the camera looks a little down, so it is set higher than it shows
    FLY0, FLY1 = 6, 15                     # in the air from frame 6 to 15
    def pose(f):
        """(position, width stretch, height stretch) at frame f"""
        if f <= 3:
            return L0, 1, 1
        if f < FLY0:                       # crouch before the jump
            k = {4: (1.06, 0.9), 5: (1.12, 0.8)}[f]
            return L0, k[0], k[1]
        if f <= FLY1:
            t = (f - FLY0) / (FLY1 - FLY0)
            p = L0.lerp(T, t) + Vector((0, 0, 0.75 * 4 * t * (1 - t)))     # an arc up and over
            sy = 1.12 if t < 0.25 or t > 0.7 else 1.0                       # stretched leaving and coming in
            return p, 1 / math.sqrt(sy), sy
        hop = {16: (0, 1.26, 0.70), 17: (0.06, 0.93, 1.12), 18: (0.1, 0.98, 1.04), 19: (0.11, 1, 1),
               20: (0.07, 1, 1), 21: (0, 1.08, 0.9), 22: (0, 0.98, 1.03), 23: (0, 1.01, 0.99)}
        z, sx, sy = hop.get(f, (0, 1, 1))
        return T + Vector((0, 0, z)), sx, sy
    for f in range(1, END + 1):
        if f > NI and f % 8:
            continue                       # after the landing it just stays (a few keys hold it)
        pos, sx, sy = pose(min(f, NI + 1))
        p54.scale = (S0.x * sx, S0.y * sy, S0.z)
        p54.location = pos - xax * (w54 * (sx - 1) / 2)      # squash about its middle, feet down
        p54.keyframe_insert('location', frame=f); p54.keyframe_insert('scale', frame=f)
    # "ling" squashes a little where the pour lands on it, and springs back
    hit = t_pour + 5 + NI
    ls0 = ling.scale.copy()
    for f, (sx, sy) in ((hit - 1, (1, 1)), (hit + 2, (1.04, 0.93)), (hit + 5, (0.99, 1.03)), (hit + 8, (1, 1))):
        ling.scale = (ls0.x * sx, ls0.y * sy, ls0.z); ling.keyframe_insert('scale', frame=f)

    if MODE == 'spin':
        # the empty carton (straw and all) turns half round on its own spot; "ling" stays
        bpy.context.view_layer.update()
        c = sum((o.matrix_world.translation for o in carton_parts if o.name.startswith('Juice_Carton')), Vector())
        piv = bpy.data.objects.new('SpinPivot', None)
        sc.collection.objects.link(piv)
        piv.location = (c.x, c.y, 0)
        bpy.context.view_layer.update()
        sc.frame_set(END)                       # freeze everything at the end of the pour, then hang it on the pivot
        for o in [o for o in carton_parts if not o.name.startswith('Print_54')] + straw_parts + [inside]:   # 54 is on LING now
            mw = o.matrix_world.copy()
            if o.animation_data:
                o.animation_data_clear()
            o.parent = piv
            o.matrix_world = mw
        for i in range(NS + 1):                 # half a turn that swings a little past and settles back (ease-out-back)
            t = i / NS
            e = 1 + 2.3 * (t - 1) ** 3 + 1.3 * (t - 1) ** 2
            e = e if t > 0.5 else 4 * t * t * t   # ease in from rest
            piv.rotation_euler = (0, 0, math.pi * e); piv.keyframe_insert('rotation_euler', frame=END + i, index=2)
        sc.frame_start, sc.frame_end = END + 1, END + NS
        if LABEL_JSON:
            import json
            from bpy_extras.object_utils import world_to_camera_view
            sc.frame_set(END + NS)
            pts = [world_to_camera_view(sc, cam, label.matrix_world @ v.co) for v in label.data.vertices]
            xs, ys = [p.x for p in pts], [1 - p.y for p in pts]
            json.dump({'pour': END, 'spin': NS, 'label': {'x': min(xs), 'y': min(ys), 'w': max(xs) - min(xs), 'h': max(ys) - min(ys)}},
                      open(LABEL_JSON, 'w'), indent=1)
            print('label', LABEL_JSON)
    sc.render.filepath = os.path.join(OUTD, 'f_')
    bpy.ops.render.render(animation=True)
    print('frames', OUTD, MODE, sc.frame_start, sc.frame_end)


main()
