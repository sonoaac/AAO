# Igbo neighbourhood for Afroslang - Sims-style isometric 2D art from Blender.
#
#   blender -b -P igbo_village.py -- <public_out_dir> <layout_json> [percent] [only]
#
# Renders (orthographic, fixed iso camera):
#   ground.webp          earth, road, palms, farms, background homes (no places)
#   place_<id>.webp      each of the 7 places cut out, with its own shadow
# and writes layout JSON: where the road and every place land on screen
# (1000 x 640 units, the WorldScene viewBox), plus host positions.
import bpy, bmesh, math, json, os, sys, random
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index('--') + 1:]
OUT = os.path.abspath(argv[0])
LAYOUT = os.path.abspath(argv[1])
PERCENT = int(argv[2]) if len(argv) > 2 else 100
ONLY = argv[3] if len(argv) > 3 else 'all'          # all | ground | <place id> | none
os.makedirs(OUT, exist_ok=True)
random.seed(11)

W, H = 1000, 640                 # layout units (WorldScene viewBox)
RES = (2000, 1280)               # render pixels at 100 %
ORTHO = 46.0                     # world units across the frame

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ── Materials ────────────────────────────────────────────────────────────────
def lin(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

MATS = {}
def mat(name, hexcol, rough=0.9, vary=0.12, scale=1.2, emit=0.0):
    """Flat colour with gentle painterly variation (object-space noise)."""
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    c = lin(hexcol)
    if vary > 0:
        tc = nt.nodes.new('ShaderNodeTexCoord')
        nz = nt.nodes.new('ShaderNodeTexNoise')
        nz.inputs['Scale'].default_value = scale
        nz.inputs['Detail'].default_value = 4
        rp = nt.nodes.new('ShaderNodeValToRGB')
        rp.color_ramp.elements[0].position = 0.3
        rp.color_ramp.elements[1].position = 0.7
        rp.color_ramp.elements[0].color = (*[x * (1 - vary) for x in c], 1)
        rp.color_ramp.elements[1].color = (*[min(1, x * (1 + vary)) for x in c], 1)
        nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
        nt.links.new(nz.outputs['Fac'], rp.inputs['Fac'])
        nt.links.new(rp.outputs['Color'], b.inputs['Base Color'])
    else:
        b.inputs['Base Color'].default_value = (*c, 1)
    b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = (*c, 1)
        b.inputs['Emission Strength'].default_value = emit
    MATS[name] = m
    return m

def ground_mat():
    m = bpy.data.materials.new('Ground')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 1.0
    tc = nt.nodes.new('ShaderNodeTexCoord')
    big = nt.nodes.new('ShaderNodeTexNoise'); big.inputs['Scale'].default_value = 0.09; big.inputs['Detail'].default_value = 5
    rp = nt.nodes.new('ShaderNodeValToRGB')
    e = rp.color_ramp.elements
    e[0].position = 0.36; e[0].color = (*lin('#b8a560'), 1)       # dry grass patches
    e[1].position = 0.5; e[1].color = (*lin('#d99a5b'), 1)       # warm sandy earth (Igbo Village ref)
    e.new(0.7).color = (*lin('#cf8c4f'), 1)
    fine = nt.nodes.new('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 2.2
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'
    mix.inputs['Factor'].default_value = 0.18
    nt.links.new(tc.outputs['Object'], big.inputs['Vector'])
    nt.links.new(tc.outputs['Object'], fine.inputs['Vector'])
    nt.links.new(big.outputs['Fac'], rp.inputs['Fac'])
    nt.links.new(rp.outputs['Color'], mix.inputs['A'])
    nt.links.new(fine.outputs['Color'], mix.inputs['B'])
    nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
    return m

def zinc_mat():
    m = bpy.data.materials.new('Zinc')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.65
    b.inputs['Metallic'].default_value = 0.3
    tc = nt.nodes.new('ShaderNodeTexCoord')
    wv = nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 7; wv.bands_direction = 'X'
    rust = nt.nodes.new('ShaderNodeTexNoise'); rust.inputs['Scale'].default_value = 0.8
    rr = nt.nodes.new('ShaderNodeValToRGB')
    rr.color_ramp.elements[0].position = 0.5; rr.color_ramp.elements[0].color = (*lin('#9a9c97'), 1)
    rr.color_ramp.elements[1].position = 0.68; rr.color_ramp.elements[1].color = (*lin('#9a5a38'), 1)
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'
    mix.inputs['Factor'].default_value = 0.25
    nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
    nt.links.new(tc.outputs['Object'], rust.inputs['Vector'])
    nt.links.new(rust.outputs['Fac'], rr.inputs['Fac'])
    nt.links.new(rr.outputs['Color'], mix.inputs['A'])
    nt.links.new(wv.outputs['Color'], mix.inputs['B'])
    nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
    return m

def tex_mat(name, kind, cols, scale=1.0, bump=0.3, rough=0.9, metal=0.0):
    """Textured materials for the realism pass (12/07, user's house sheet + top-down town refs).
    kind: brick | adobe | thatch | zinc | plank | leaf | tile | ground. Object-space, with bump."""
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; L = nt.links; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    tc = nt.nodes.new('ShaderNodeTexCoord')
    def node(t, **kw):
        n = nt.nodes.new(t)
        for k, v in kw.items():
            n.inputs[k].default_value = v
        return n
    def ramp(fac, stops):
        r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
        e[0].position, e[0].color = stops[0][0], (*lin(stops[0][1]), 1)
        e[1].position, e[1].color = stops[1][0], (*lin(stops[1][1]), 1)
        for pos, col in stops[2:]:
            e.new(pos).color = (*lin(col), 1)
        L.new(fac, r.inputs['Fac']); return r
    def mapped(sx, sy, sz):
        mp = node('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx * scale, sy * scale, sz * scale)
        L.new(tc.outputs['Object'], mp.inputs['Vector']); return mp.outputs['Vector']
    def mul_col(a, bcol, f):
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'
        mx.inputs['Factor'].default_value = f; L.new(a, mx.inputs['A']); L.new(bcol, mx.inputs['B']); return mx.outputs['Result']
    def bump_from(h, strength, dist=0.05):
        bp = node('ShaderNodeBump', Strength=strength, Distance=dist); L.new(h, bp.inputs['Height'])
        L.new(bp.outputs['Normal'], b.inputs['Normal'])
    grime = node('ShaderNodeTexNoise', Scale=0.7, Detail=6); L.new(tc.outputs['Object'], grime.inputs['Vector'])
    grime_c = ramp(grime.outputs['Fac'], [(0.35, '#8a8a8a'), (0.65, '#ffffff')]).outputs['Color']
    if kind == 'brick':        # bricks on walls: map (x + y, z)
        sep = nt.nodes.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs['Vector'])
        add = node('ShaderNodeMath'); add.operation = 'ADD'; L.new(sep.outputs['X'], add.inputs[0]); L.new(sep.outputs['Y'], add.inputs[1])
        com = nt.nodes.new('ShaderNodeCombineXYZ'); L.new(add.outputs['Value'], com.inputs['X']); L.new(sep.outputs['Z'], com.inputs['Y'])
        br = node('ShaderNodeTexBrick', Scale=2.2 * scale, **{'Mortar Size': 0.03, 'Brick Width': 0.6, 'Row Height': 0.25})
        br.inputs['Color1'].default_value = (*lin(cols[0]), 1); br.inputs['Color2'].default_value = (*lin(cols[1]), 1)
        br.inputs['Mortar'].default_value = (*lin(cols[2]), 1); br.offset = 0.5; br.squash = 1.0
        L.new(com.outputs['Vector'], br.inputs['Vector'])
        L.new(mul_col(br.outputs['Color'], grime_c, 0.5), b.inputs['Base Color'])
        inv = node('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
        L.new(br.outputs['Fac'], inv.inputs[1]); bump_from(inv.outputs['Value'], bump, 0.03)
    elif kind == 'adobe':      # smooth hand-plastered mud with darker stains near the ground
        nz = node('ShaderNodeTexNoise', Detail=8, Roughness=0.6); L.new(mapped(1.5, 1.5, 1.5), nz.inputs['Vector'])
        c = ramp(nz.outputs['Fac'], [(0.3, cols[1]), (0.7, cols[0])])
        L.new(mul_col(c.outputs['Color'], grime_c, 0.45), b.inputs['Base Color'])
        fine = node('ShaderNodeTexNoise', Scale=9 * scale, Detail=6); L.new(tc.outputs['Object'], fine.inputs['Vector'])
        bump_from(fine.outputs['Fac'], bump, 0.04)
    elif kind == 'thatch':     # straw strands running down the slope
        v = mapped(26, 26, 1.6)
        nz = node('ShaderNodeTexNoise', Scale=1.0, Detail=10, Roughness=0.7); L.new(v, nz.inputs['Vector'])
        wv = node('ShaderNodeTexWave', Scale=3.0, Distortion=6, Detail=4); wv.bands_direction = 'Z'
        L.new(v, wv.inputs['Vector'])
        mx = node('ShaderNodeMath'); mx.operation = 'MULTIPLY'; L.new(nz.outputs['Fac'], mx.inputs[0]); L.new(wv.outputs['Fac'], mx.inputs[1])
        c = ramp(mx.outputs['Value'], [(0.05, cols[2]), (0.25, cols[1]), (0.55, cols[0])])
        L.new(mul_col(c.outputs['Color'], grime_c, 0.35), b.inputs['Base Color'])
        bump_from(mx.outputs['Value'], bump, 0.08)
    elif kind == 'zinc':       # corrugated sheet with rust runs
        wv = node('ShaderNodeTexWave', Scale=9 * scale, Distortion=0); wv.bands_direction = 'X'; wv.wave_profile = 'SIN'
        L.new(tc.outputs['Object'], wv.inputs['Vector'])
        rs = node('ShaderNodeTexNoise', Detail=8, Roughness=0.65); L.new(mapped(2.5, 0.6, 2.5), rs.inputs['Vector'])
        c = ramp(rs.outputs['Fac'], [(0.42, cols[0]), (0.56, cols[1]), (0.7, cols[2])])
        L.new(mul_col(c.outputs['Color'], grime_c, 0.3), b.inputs['Base Color'])
        bump_from(wv.outputs['Fac'], bump, 0.05)
    elif kind == 'plank':      # boards with grain (doors, beams, stalls)
        sep = nt.nodes.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs['Vector'])
        add = node('ShaderNodeMath'); add.operation = 'ADD'; L.new(sep.outputs['X'], add.inputs[0]); L.new(sep.outputs['Y'], add.inputs[1])
        k = node('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = 5.0 * scale; L.new(add.outputs['Value'], k.inputs[0])
        fr = node('ShaderNodeMath'); fr.operation = 'FRACT'; L.new(k.outputs['Value'], fr.inputs[0])
        gap = node('ShaderNodeMath'); gap.operation = 'GREATER_THAN'; gap.inputs[1].default_value = 0.07; L.new(fr.outputs['Value'], gap.inputs[0])
        gr = node('ShaderNodeTexNoise', Detail=6); L.new(mapped(30, 30, 1.2), gr.inputs['Vector'])
        c = ramp(gr.outputs['Fac'], [(0.3, cols[1]), (0.7, cols[0])])
        dark = node('ShaderNodeMix'); dark.data_type = 'RGBA'; L.new(gap.outputs['Value'], dark.inputs['Factor'])
        dark.inputs['A'].default_value = (*lin(cols[2]), 1); L.new(c.outputs['Color'], dark.inputs['B'])
        L.new(mul_col(dark.outputs['Result'], grime_c, 0.35), b.inputs['Base Color'])
        bump_from(gap.outputs['Value'], bump, 0.02)
    elif kind == 'tile':       # clay roof (brick-house ref): rough rendered clay, faint rows
        nz = node('ShaderNodeTexNoise', Detail=10, Roughness=0.7); L.new(mapped(6, 6, 6), nz.inputs['Vector'])
        c = ramp(nz.outputs['Fac'], [(0.3, cols[1]), (0.7, cols[0])])
        L.new(mul_col(c.outputs['Color'], grime_c, 0.35), b.inputs['Base Color'])
        bump_from(nz.outputs['Fac'], bump, 0.04)
    elif kind == 'leaf':       # clumped canopy
        vo = node('ShaderNodeTexVoronoi', Scale=3.2 * scale); L.new(tc.outputs['Object'], vo.inputs['Vector'])
        nz = node('ShaderNodeTexNoise', Scale=1.2, Detail=4); L.new(tc.outputs['Object'], nz.inputs['Vector'])
        add = node('ShaderNodeMath'); add.operation = 'ADD'
        a1 = node('ShaderNodeMath'); a1.operation = 'MULTIPLY'; a1.inputs[1].default_value = 0.6; L.new(vo.outputs['Distance'], a1.inputs[0])
        L.new(a1.outputs['Value'], add.inputs[0]); L.new(nz.outputs['Fac'], add.inputs[1])
        c = ramp(add.outputs['Value'], [(0.35, cols[0]), (0.7, cols[1]), (0.95, cols[2])])
        L.new(c.outputs['Color'], b.inputs['Base Color'])
        bump_from(vo.outputs['Distance'], bump, 0.15)
    elif kind == 'ground':     # dusty sand, darker earth patches, dry grass, fine grit
        big = node('ShaderNodeTexNoise', Scale=0.07, Detail=6, Roughness=0.6); L.new(tc.outputs['Object'], big.inputs['Vector'])
        c = ramp(big.outputs['Fac'], [(0.34, cols[3]), (0.42, cols[2]), (0.55, cols[0]), (0.72, cols[1])])
        grit = node('ShaderNodeTexNoise', Scale=14, Detail=8, Roughness=0.8); L.new(tc.outputs['Object'], grit.inputs['Vector'])
        gc = ramp(grit.outputs['Fac'], [(0.3, '#b9b0a2'), (0.7, '#ffffff')])
        L.new(mul_col(c.outputs['Color'], gc.outputs['Color'], 0.28), b.inputs['Base Color'])
        bump_from(grit.outputs['Fac'], bump, 0.05)
    MATS[name] = m
    return m

M = {
    'mud': tex_mat('Mud', 'adobe', ['#c08458', '#a46a43'], bump=0.25), 'mudDark': tex_mat('MudDark', 'adobe', ['#94603e', '#7a4c31'], bump=0.3),
    'brick': tex_mat('Brick', 'brick', ['#a8694a', '#8f573c', '#c9a47e'], bump=0.6),
    'adobe': tex_mat('Adobe', 'adobe', ['#d49a62', '#bf8550'], bump=0.2),
    'tile': tex_mat('Tile', 'tile', ['#9c5a3e', '#84472f'], bump=0.4),
    'glass': mat('Glass', '#3d4a52', rough=0.25, vary=0.05),
    'plaster': tex_mat('Plaster', 'adobe', ['#dcc09a', '#c7a881'], bump=0.15), 'cream': mat('Cream', '#f2e3c6', vary=0.03),
    'teal': mat('Teal', '#2f7466', vary=0.06), 'blue': mat('Blue', '#2c4a6e', vary=0.05),
    'thatch': tex_mat('Thatch', 'thatch', ['#c9aa6c', '#a88a52', '#6e5733'], bump=0.9), 'wood': tex_mat('Wood', 'plank', ['#8a6440', '#6e4e31', '#3a281a'], scale=1.0, bump=0.3),
    'woodDark': tex_mat('WoodDark', 'plank', ['#5e4430', '#4a3424', '#251810'], scale=0.6, bump=0.2), 'door': tex_mat('Door', 'plank', ['#7b5a3a', '#5f4429', '#2a1c12'], scale=1.6, bump=0.5),
    'leaf': tex_mat('Leaf', 'leaf', ['#2f5a45', '#4d7a58', '#7a9c64'], bump=0.6), 'leafDark': tex_mat('LeafDark', 'leaf', ['#26493a', '#3c6a4e', '#5f8a58'], bump=0.6),
    'red': mat('Red', '#b8322a', vary=0.05), 'gold': mat('Gold', '#e0a426', vary=0.05),
    'stone': mat('Stone', '#8a8178', vary=0.2, scale=5), 'pot': mat('Pot', '#2a2522', rough=0.6, vary=0.05),
    'yam': mat('Yam', '#8b5e3c', vary=0.2, scale=8), 'tomato': mat('Tomato', '#c0392b', rough=0.5, vary=0.05),
    'pepper': mat('Pepper', '#d8692b', rough=0.5, vary=0.05), 'skin': mat('DrumSkin', '#e9d6b0', vary=0.05),
    'dust': tex_mat('Dust', 'adobe', ['#e8d6b0', '#dcc69a'], scale=0.6, bump=0.15), 'dustEdge': mat('DustEdge', '#bfa37a', vary=0.1),
    'swept': tex_mat('Swept', 'adobe', ['#e6cfa2', '#d6bb88'], scale=0.6, bump=0.12), 'fire': mat('Fire', '#d9822b', emit=1.5, vary=0),
    'mound': mat('Mound', '#9c4e2b', vary=0.1, scale=3), 'zinc': tex_mat('Zinc', 'zinc', ['#9ea19c', '#8a7c6a', '#8c4f30'], bump=0.5, rough=0.55, metal=0.35),
    'ground': tex_mat('Ground', 'ground', ['#d8b47c', '#c99f68', '#b49a62', '#8f8a4e'], bump=0.25, rough=1.0),
}

# ── Object helpers ───────────────────────────────────────────────────────────
COLLS = {}
CUR = [None]
def use(name):
    if name not in COLLS:
        c = bpy.data.collections.new(name)
        scene.collection.children.link(c)
        COLLS[name] = c
    CUR[0] = COLLS[name]

def link(ob, m=None):
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    CUR[0].objects.link(ob)
    if m is not None:
        ob.data.materials.append(m)
    return ob

def bevel(ob, w=0.05, seg=2):
    md = ob.modifiers.new('Bevel', 'BEVEL'); md.width = w; md.segments = seg
    return ob

def box(loc, size, m, rot=0.0, bv=0.05):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=(0, 0, rot))
    ob = bpy.context.object
    ob.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bv:
        bevel(ob, bv)
    return link(ob, m)

def cyl(loc, r, h, m, r2=None, verts=16, rot=(0, 0, 0), bv=0.0):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r if r2 is None else r2, depth=h, location=loc, rotation=rot)
    ob = bpy.context.object
    if bv:
        bevel(ob, bv)
    return link(ob, m)

def ball(loc, scale, m, sub=2, lumpy=0.0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=1, location=loc)
    ob = bpy.context.object
    ob.scale = scale
    if lumpy:
        tex = bpy.data.textures.new('lump', 'CLOUDS'); tex.noise_scale = 0.6
        d = ob.modifiers.new('Displace', 'DISPLACE'); d.texture = tex; d.strength = lumpy
    return link(ob, m)

def rod(a, b, r, m, r2=None, verts=10):
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r if r2 is None else r2, depth=d.length, location=(a + b) / 2)
    ob = bpy.context.object
    ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return link(ob, m)

def mesh_obj(name, verts, faces, m, solid=0.0):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    scene.collection.objects.link(ob)
    if solid:
        s = ob.modifiers.new('Solid', 'SOLIDIFY'); s.thickness = solid
    return link(ob, m)

def gable(c, length, width, height, m, z0):
    """Gabled roof (ridge along X) sitting at height z0."""
    hl, hw = length / 2, width / 2
    v = [(-hl, -hw, 0), (hl, -hw, 0), (hl, hw, 0), (-hl, hw, 0), (-hl, 0, height), (hl, 0, height)]
    v = [(c.x + x, c.y + y, z0 + z) for x, y, z in v]
    return mesh_obj('Gable', v, [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)], m)

def hip(c, w, d, h, m, z0):
    """Hipped (pyramid-like) thatch roof over a w x d plan."""
    ob = cyl((c.x, c.y, z0 + h / 2), 1, h, m, r2=0.06, verts=4, rot=(0, 0, math.radians(45)))
    ob.scale = (w / math.sqrt(2), d / math.sqrt(2), 1)
    return ob

# ── Camera (fixed iso view) + screen <-> ground ──────────────────────────────
cam_data = bpy.data.cameras.new('Cam'); cam_data.type = 'ORTHO'; cam_data.ortho_scale = ORTHO
cam = bpy.data.objects.new('Cam', cam_data); scene.collection.objects.link(cam)
# 12/07: near top-down and square to the screen, like the user's top-down town reference
cam.rotation_euler = (math.radians(38), 0, 0)
fwd = cam.rotation_euler.to_matrix() @ Vector((0, 0, -1))
cam.location = -fwd * 80
scene.camera = cam
scene.render.resolution_x, scene.render.resolution_y = RES
scene.render.resolution_percentage = PERCENT
bpy.context.view_layer.update()

BACK = Vector((fwd.x, fwd.y, 0)).normalized()                 # "further away" on the ground
RIGHT = (cam.rotation_euler.to_matrix() @ Vector((1, 0, 0)))
RIGHT = Vector((RIGHT.x, RIGHT.y, 0)).normalized()             # screen right on the ground

def ground_at(u, v):
    """Layout point (u, v) -> point on the ground plane z = 0."""
    nx, ny = u / W - 0.5, 0.5 - v / H
    local = Vector((nx * ORTHO, ny * ORTHO * H / W, 0))
    p0 = cam.matrix_world @ local
    t = -p0.z / fwd.z
    return p0 + fwd * t

def to_screen(p):
    co = world_to_camera_view(scene, cam, Vector(p))
    return [round(co.x * W, 1), round((1 - co.y) * H, 1)]

# ── Road (screen-space plan -> smooth -> ground) ─────────────────────────────
PLAN = [(-20, 620), (150, 606), (420, 604), (700, 600), (870, 590), (945, 545), (935, 475), (860, 434),
        (760, 430), (480, 428), (220, 426), (115, 402), (78, 340), (128, 282), (300, 262), (720, 256), (900, 248), (1020, 240)]

def catmull(pts, n=10):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = map(Vector, (P[i - 1], P[i], P[i + 1], P[i + 2]))
        for k in range(n):
            t = k / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(Vector(pts[-1]))
    return out

ROAD2D = catmull(PLAN, 10)
ROAD3D = [ground_at(p.x, p.y) for p in ROAD2D]

def ribbon(pts, width, z, m, name):
    verts, faces = [], []
    for i, p in enumerate(pts):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, len(pts) - 1)]
        t = (b - a); t.z = 0; t.normalize()
        n = Vector((-t.y, t.x, 0))
        verts += [tuple(p + n * width / 2 + Vector((0, 0, z))), tuple(p - n * width / 2 + Vector((0, 0, z)))]
        if i:
            j = 2 * i
            faces.append((j - 2, j - 1, j + 1, j))
    return mesh_obj(name, verts, faces, m)

def near_road(p, dist):
    return any((Vector((q.x, q.y)) - Vector((p.x, p.y))).length < dist for q in ROAD3D)

# ── People-free places (hosts are drawn by the site) ─────────────────────────
def window(p, facing, w=0.62, hgt=0.55):
    """Framed window with dark glass and two plank shutters folded open. facing: 'front' (-Y) or 'right' (+X)."""
    fx, fy = (w, 0.08) if facing == 'front' else (0.08, w)
    box(p, (fx + 0.14, fy + 0.02, hgt + 0.14), M['woodDark'], bv=0.02)
    q = (p[0] + (0.0 if facing == 'front' else 0.03), p[1] + (-0.03 if facing == 'front' else 0.0), p[2])
    box(q, (fx, fy, hgt), M['glass'], bv=0.01)
    for sgn in (-1, 1):
        if facing == 'front':
            box((p[0] + sgn * (w / 2 + 0.2), p[1] - 0.05, p[2]), (0.3, 0.05, hgt + 0.05), M['door'], bv=0.01)
        else:
            box((p[0] + 0.05, p[1] + sgn * (w / 2 + 0.2), p[2]), (0.05, 0.3, hgt + 0.05), M['door'], bv=0.01)

def roof_rocks(c, w, d, h, rise, n=8):
    """Stones holding a tin roof down (house-type sheet: mud shack)."""
    for k in range(n):
        side = 1 if k % 2 else -1
        x = c.x - w / 2 + (k + 0.5) / n * w + random.uniform(-0.15, 0.15)
        yy = side * (d / 4 + random.uniform(-0.2, 0.2))
        z = h + rise * (1 - abs(yy) / (d / 2)) + 0.08
        ob = ball((x, c.y + yy, z), (random.uniform(0.14, 0.22), random.uniform(0.12, 0.18), 0.1), M['stone'], sub=2, lumpy=0.03)
        ob.rotation_euler = (0, 0, random.uniform(0, 3))

def house(c, w, d, h, wall, roof='zinc', uli=False, door=True, windows=True):
    box((c.x, c.y, h / 2), (w, d, h), wall, bv=0.06)
    box((c.x, c.y, 0.22), (w + 0.06, d + 0.06, 0.44), M['mudDark'], bv=0.03)
    if door:
        box((c.x - w * 0.12, c.y - d / 2 - 0.02, h * 0.4 + 0.02), (0.9, 0.06, h * 0.8 + 0.1), M['woodDark'], bv=0.01)   # frame
        box((c.x - w * 0.12, c.y - d / 2 - 0.05, h * 0.4), (0.75, 0.06, h * 0.8), M['door'], bv=0.01)
    if windows:
        window((c.x + w * 0.28, c.y - d / 2 - 0.03, h * 0.6), 'front')
        window((c.x + w / 2 + 0.03, c.y - d * 0.1, h * 0.6), 'right')
    if uli:
        for side in ('front', 'right'):
            for k in range(5):
                t = (k + 0.5) / 5
                if side == 'front':
                    p = (c.x - w / 2 + t * w, c.y - d / 2 - 0.03, h * 0.78)
                    box(p, (0.32, 0.03, 0.05), M['cream'], rot=math.radians(25 if k % 2 else -25), bv=0)
                    ball((p[0], p[1], h * 0.66), (0.06, 0.02, 0.06), M['cream'], sub=1)
                else:
                    p = (c.x + w / 2 + 0.03, c.y - d / 2 + t * d, h * 0.78)
                    box(p, (0.03, 0.32, 0.05), M['cream'], rot=math.radians(25 if k % 2 else -25), bv=0)
                    ball((p[0], p[1], h * 0.66), (0.02, 0.06, 0.06), M['cream'], sub=1)
    if roof == 'zinc':
        gable(c, w + 0.7, d + 0.8, 1.1, M['zinc'], h)
        for sx in (-1, 1):                                                  # rafter ends poking out under the eaves
            for k in range(3):
                y = c.y - (d + 0.8) / 2 + 0.25 + k * ((d + 0.8) - 0.5) / 2
                rod((c.x + sx * (w / 2 - 0.1), y, h + 0.05), (c.x + sx * (w / 2 + 0.45), y, h + 0.05), 0.06, M['woodDark'], verts=6)
        roof_rocks(c, w + 0.7, d + 0.8, h, 1.1, n=random.choice((0, 6, 9)))
    elif roof == 'tile':
        gable(c, w + 0.8, d + 0.9, 1.2, M['tile'], h)
        box((c.x - w * 0.3, c.y + d * 0.1, h + 1.2), (0.5, 0.5, 0.9), M['brick'], bv=0.03)                   # chimney
        box((c.x - w * 0.3, c.y + d * 0.1, h + 1.67), (0.62, 0.62, 0.08), M['woodDark'], bv=0.01)
    else:
        hip(c, w + 1.1, d + 1.1, 1.7, M['thatch'], h - 0.05)

def round_hut(c, r=1.35, h=1.7):
    """Round mud hut with a conical thatch roof and topknot (house-type sheet, top left)."""
    cyl((c.x, c.y, h / 2), r, h, M['mud'], verts=28, bv=0.04)
    cyl((c.x, c.y, 0.15), r + 0.05, 0.3, M['mudDark'], verts=28)
    box((c.x, c.y - r + 0.02, h * 0.42), (0.75, 0.12, h * 0.84), tex_mat('Bamboo', 'plank', ['#c9ad6e', '#a98d52', '#5e4a2a'], scale=3.0, bump=0.4), bv=0.01)
    cyl((c.x, c.y, h + 0.85), r + 0.75, 1.7, M['thatch'], r2=0.15, verts=28)
    cyl((c.x, c.y, h + 1.85), 0.18, 0.4, M['thatch'], r2=0.04, verts=10)

def adobe_house(c, w=3.6, d=2.2, h=2.1):
    """Flat-roofed adobe with beam ends, a parapet and arched niches (house-type sheet, bottom left)."""
    box((c.x, c.y, h / 2), (w, d, h), M['adobe'], bv=0.08)
    box((c.x, c.y, h + 0.1), (w + 0.1, d + 0.1, 0.2), M['adobe'], bv=0.06)
    box((c.x + w * 0.25, c.y + d * 0.1, h + 0.4), (w * 0.4, d * 0.6, 0.4), M['adobe'], bv=0.06)          # raised parapet block
    for k in range(7):
        x = c.x - w / 2 + 0.2 + k * (w - 0.4) / 6
        rod((x, c.y - d / 2 + 0.2, h - 0.1), (x, c.y - d / 2 - 0.35, h - 0.1), 0.07, M['woodDark'], verts=6)
    for k, dx in enumerate((-0.25, 0.05, 0.35)):                                                       # arched niches
        x = c.x + dx * w
        box((x, c.y - d / 2 - 0.01, h * 0.72), (0.18, 0.04, 0.26), M['door'], bv=0)
        ball((x, c.y - d / 2 - 0.01, h * 0.72 + 0.13), (0.09, 0.02, 0.09), M['door'], sub=1)
    box((c.x - w * 0.32, c.y - d / 2 - 0.04, h * 0.4), (0.8, 0.06, h * 0.8), M['door'], bv=0.01)
    window((c.x + w * 0.05, c.y - d / 2 - 0.03, h * 0.45), 'front', w=0.5, hgt=0.5)

def shack(c, w=3.6, d=2.0, h=1.75):
    """Mud shack with sticks in the walls and a tin roof held by rocks (house-type sheet, bottom right)."""
    box((c.x, c.y, h / 2), (w, d, h), M['mudDark'], bv=0.05)
    for k in range(6):
        x = c.x - w / 2 + 0.3 + k * (w - 0.6) / 5
        rod((x, c.y - d / 2 - 0.03, 0.1), (x + random.uniform(-0.1, 0.1), c.y - d / 2 - 0.03, h - 0.05), 0.04, M['wood'], verts=5)
    box((c.x - w * 0.15, c.y - d / 2 - 0.05, h * 0.42), (0.7, 0.06, h * 0.84), M['door'], bv=0.01)
    box((c.x + w * 0.25, c.y - d / 2 - 0.05, h * 0.6), (0.45, 0.06, 0.4), M['door'], bv=0.01)
    mesh_obj('ShackRoof', [(c.x - w / 2 - 0.3, c.y - d / 2 - 0.4, h + 0.05), (c.x + w / 2 + 0.3, c.y - d / 2 - 0.4, h + 0.05),
                           (c.x + w / 2 + 0.3, c.y + d / 2 + 0.3, h + 0.45), (c.x - w / 2 - 0.3, c.y + d / 2 + 0.3, h + 0.45)],
             [(0, 1, 2, 3)], M['zinc'], solid=0.04)
    for k in range(9):
        t = (k + 0.5) / 9
        x = c.x - w / 2 + t * w + random.uniform(-0.1, 0.1); yy = random.uniform(-0.4, 0.4) * d
        z = h + 0.05 + 0.4 * ((yy + d / 2 + 0.4) / (d + 0.7)) + 0.09
        ob = ball((x, c.y + yy, z), (random.uniform(0.14, 0.22), random.uniform(0.12, 0.18), 0.1), M['stone'], sub=2, lumpy=0.03)
        ob.rotation_euler = (0, 0, random.uniform(0, 3))

def round_tree(p, s=1.0):
    """Round, dense canopy tree like the top-down town reference."""
    cyl((p.x, p.y, 0.9 * s), 0.22 * s, 1.8 * s, M['woodDark'], r2=0.16 * s, verts=8)
    lm = random.choice((M['leaf'], M['leafDark']))
    for k in range(random.randint(5, 8)):
        a = random.uniform(0, math.tau); rr = random.uniform(0.3, 1.0) * s
        r = random.uniform(0.75, 1.15) * s
        ball((p.x + rr * math.cos(a), p.y + rr * math.sin(a), (2.2 + random.uniform(-0.2, 0.5)) * s), (r, r, r * 0.8), lm, sub=3, lumpy=0.18 * s)
    ball((p.x, p.y, 2.9 * s), (1.0 * s, 1.0 * s, 0.75 * s), lm, sub=3, lumpy=0.18 * s)

def palm(p, s=1.0, lean=(0.25, 0.1)):
    hgt = 3.6 * s
    prev = Vector((p.x, p.y, 0))
    top = prev
    for i in range(6):
        t = (i + 1) / 6
        nxt = Vector((p.x + lean[0] * t * t * hgt * 0.5, p.y + lean[1] * t * t * hgt * 0.5, hgt * t))
        rod(prev, nxt, 0.2 * s * (1 - 0.3 * (t - 1 / 6)), M['woodDark'], r2=0.2 * s * (1 - 0.3 * t), verts=8)
        prev = top = nxt
    for k in range(14):
        a = k / 14 * math.tau + random.uniform(-0.15, 0.15)
        up = k % 2 == 0
        L = (2.4 + random.uniform(-0.2, 0.4) - (0.5 if up else 0)) * s
        dvec = Vector((math.cos(a), math.sin(a), 0))
        side = Vector((-dvec.y, dvec.x, 0))
        verts, faces = [], []
        for j in range(8):
            u = j / 7
            ctr = top + dvec * L * u + Vector((0, 0, ((0.9 if up else 0.35) * u - (1.2 if up else 1.6) * u * u) * s))
            wdt = (0.5 * math.sin(math.pi * min(1, u * 1.1)) + 0.03) * s
            verts += [tuple(ctr + side * wdt), tuple(ctr - side * wdt)]
            if j:
                q = 2 * j
                faces.append((q - 2, q - 1, q + 1, q))
        mesh_obj('Frond', verts, faces, M['leaf'] if k % 2 else M['leafDark'], solid=0.03)
    for k in range(4):
        a = k * math.pi / 2
        ball((top.x + 0.18 * s * math.cos(a), top.y + 0.18 * s * math.sin(a), top.z - 0.2 * s), (0.16 * s,) * 3, mat('Nut', '#8a3a1f'), sub=1)

def bush(p, s=1.0):
    for k in range(3):
        ball((p.x + random.uniform(-0.5, 0.5) * s, p.y + random.uniform(-0.5, 0.5) * s, 0.4 * s),
             (0.65 * s, 0.65 * s, 0.5 * s), M['leaf'] if k % 2 else M['leafDark'], sub=3, lumpy=0.12)

def big_tree(p):
    cyl((p.x, p.y, 1.2), 0.42, 2.4, M['woodDark'], r2=0.28, verts=10)
    for k in range(4):
        a = k * math.pi / 2 + 0.4
        rod((p.x, p.y, 0.5), (p.x + 0.8 * math.cos(a), p.y + 0.8 * math.sin(a), 0), 0.18, M['woodDark'], r2=0.08, verts=6)
    for (dx, dy, dz, r) in [(0, 0, 3.4, 1.6), (1.1, 0.4, 3.0, 1.2), (-1.0, 0.3, 3.1, 1.25), (0.3, -0.9, 3.0, 1.15),
                            (-0.3, 1.0, 3.3, 1.2), (0.2, 0.1, 4.3, 1.1)]:
        ball((p.x + dx, p.y + dy, dz), (r, r, r * 0.85), M['leaf'] if r > 1.18 else M['leafDark'], sub=3, lumpy=0.25)

def stool(p):
    cyl((p.x, p.y, 0.22), 0.22, 0.44, M['wood'], r2=0.18, verts=12, bv=0.02)

# ── The seven places ─────────────────────────────────────────────────────────
def place_square(c):
    cyl((c.x, c.y, 0.015), 3.2, 0.03, M['swept'], verts=40)
    big_tree(c + RIGHT * -0.8)
    box(tuple(c + RIGHT * 1.6 + Vector((0, 0, 0.22))), (1.8, 0.45, 0.44), M['wood'], rot=math.radians(45), bv=0.12)
    stool(c + RIGHT * 0.9 - BACK * 0.9)

def place_obi(c):
    house(c, 3.6, 2.8, 2.0, M['mud'], roof='thatch', uli=True, windows=False)
    box((c.x, c.y - 1.62, 0.25), (3.0, 0.45, 0.5), M['mudDark'], bv=0.08)      # ogbo bench along the front
    stool(c + RIGHT * 2.3 - BACK * 0.6)

def place_compound(c):
    house(c + BACK * 0.6, 3.2, 2.4, 2.1, M['plaster'], roof='zinc')
    W2, D2, h = 6.2, 5.0, 1.0
    for (x, y, sx, sy) in [(0, D2 / 2, W2, 0.25), (-W2 / 2, 0, 0.25, D2), (W2 / 2, 0, 0.25, D2),
                           (-W2 / 2 + 1.25, -D2 / 2, 2.5, 0.25), (W2 / 2 - 1.25, -D2 / 2, 2.5, 0.25)]:
        p = c + BACK * 0.6 + Vector((x, y, 0))
        box((p.x, p.y, h / 2), (sx, sy, h), mat('CompoundWall', '#c27a4b'), bv=0.04)
        box((p.x, p.y, h + 0.05), (sx + 0.08, sy + 0.08, 0.1), M['mudDark'], bv=0.02)
    g = c + BACK * 0.6 + Vector((0, -D2 / 2, 0))
    for dx in (-0.55, 0.55):
        box((g.x + dx, g.y, 0.75), (1.0, 0.12, 1.5), M['blue'], bv=0.03)
    for dx in (-1.1, 1.1):
        box((g.x + dx, g.y, 0.85), (0.32, 0.32, 1.7), mat('CompoundWall', '#c27a4b'), bv=0.03)
    bush(c + BACK * 0.6 + Vector((2.2, 1.5, 0)), 0.8)

def place_school_market(c):
    """Stage 3 "Ụlọ akwụkwọ na Ahịa" (12/08): the village school (plaster block, zinc roof, blue door, a chalkboard
    sign, the Nigerian flag) and a food stall under a striped umbrella beside it, for the school + food-stall lessons."""
    cyl((c.x, c.y, 0.015), 3.6, 0.03, M['swept'], verts=40)
    s = c + BACK * 0.7 - RIGHT * 0.7
    house(s, 3.8, 2.1, 2.0, M['plaster'], roof='zinc')
    box((s.x, s.y - 1.05 - 0.04, 0.52), (3.84, 0.04, 0.16), M['blue'], bv=0)          # a painted blue band along the front
    # the chalkboard sign on two posts in front of the school
    g = s - BACK * 1.9 + RIGHT * 1.2
    for dx in (-0.5, 0.5):
        cyl((g.x + dx, g.y, 0.6), 0.05, 1.2, M['woodDark'], verts=6)
    box((g.x, g.y, 1.05), (1.25, 0.08, 0.6), M['woodDark'], bv=0.02)
    box((g.x, g.y - 0.045, 1.05), (1.1, 0.02, 0.48), mat('Chalkboard', '#22382c', vary=0.03), bv=0)
    for k in range(3):                                                                # chalk lines
        box((g.x - 0.2 + k * 0.12, g.y - 0.06, 1.12 - k * 0.1), (0.5 - k * 0.12, 0.01, 0.03), M['cream'], bv=0)
    # the flagpole with the Nigerian flag (green-white-green)
    f = s - BACK * 1.4 - RIGHT * 2.3
    cyl((f.x, f.y, 1.6), 0.045, 3.2, M['cream'], verts=8)
    cyl((f.x, f.y, 0.08), 0.3, 0.16, M['stone'], verts=12)
    for k, col in enumerate(('#1f8a4c', '#f4f1e8', '#1f8a4c')):
        box((f.x + 0.2 + k * 0.27, f.y, 2.85), (0.27, 0.03, 0.55), mat('Flag' + str(k), col, vary=0.02), bv=0)
    # the food stall: tomatoes on the table under a gold umbrella
    stall(c + RIGHT * 2.4 - BACK * 0.9, M['gold'], 'tomato')

def place_shop(c):
    w, d, h = 3.0, 2.2, 2.2
    box((c.x, c.y, h / 2), (w, d, h), M['teal'], bv=0.05)
    box((c.x, c.y - d / 2 - 0.02, 1.25), (2.3, 0.06, 1.1), M['door'], bv=0)
    for row, z in enumerate((1.0, 1.45)):
        for k in range(7):
            col = [M['gold'], M['red'], M['cream'], M['blue']][(k + row) % 4]
            box((c.x - 0.95 + k * 0.32, c.y - d / 2 - 0.08, z), (0.22, 0.1, 0.3), col, bv=0.01)
    box((c.x, c.y - d / 2 - 0.3, 0.75), (2.7, 0.5, 0.1), M['wood'], bv=0.02)
    box((c.x, c.y - d / 2 - 0.3, 0.38), (2.6, 0.4, 0.7), M['woodDark'], bv=0.02)
    for k in range(8):
        box((c.x - w / 2 + 0.19 + k * (w / 8), c.y - d / 2 - 0.45, h + 0.05), (w / 8, 0.9, 0.06),
            M['red'] if k % 2 == 0 else M['cream'], bv=0)
    gable(c, w + 0.4, d + 0.4, 0.6, M['zinc'], h)
    box((c.x, c.y - d / 2 - 0.05, h + 0.55), (2.0, 0.08, 0.45), M['cream'], bv=0.02)

def stall(p, umb, goods):
    box((p.x, p.y, 0.8), (1.6, 0.9, 0.08), M['wood'], bv=0.02)
    for dx, dy in ((-0.7, -0.35), (0.7, -0.35), (-0.7, 0.35), (0.7, 0.35)):
        cyl((p.x + dx, p.y + dy, 0.4), 0.05, 0.8, M['woodDark'], verts=6)
    cyl((p.x, p.y, 1.35), 0.04, 2.0, M['woodDark'], verts=6)
    cyl((p.x, p.y, 2.35), 1.35, 0.45, umb, r2=0.05, verts=12)
    for k in range(9):
        x = p.x - 0.55 + (k % 3) * 0.55; y = p.y - 0.25 + (k // 3) * 0.25
        if goods == 'yam':
            ob = ball((x, y, 0.95), (0.12, 0.28, 0.12), M['yam'], sub=2); ob.rotation_euler = (0, 0, random.uniform(0, 3))
        elif goods == 'tomato':
            ball((x, y, 0.93), (0.11,) * 3, M['tomato'], sub=2)
        else:
            ball((x, y, 0.92), (0.08, 0.08, 0.13), M['pepper'], sub=1)
    box((p.x + 0.9, p.y - 0.6, 0.18), (0.5, 0.5, 0.36), mat('Basket', '#b68a4a', vary=0.2, scale=6), bv=0.1)

def place_market(c):
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    stall(c - RIGHT * 2.3, M['gold'], 'yam')
    stall(c + BACK * 0.6, M['red'], 'tomato')
    stall(c + RIGHT * 2.3, M['teal'], 'pepper')

def place_kitchen(c):
    w, d = 3.0, 2.4
    box((c.x, c.y + d / 2 - 0.15, 0.9), (w, 0.3, 1.8), M['mud'], bv=0.04)
    box((c.x - w / 2 + 0.15, c.y, 0.9), (0.3, d, 1.8), M['mud'], bv=0.04)
    for dx, dy in ((w / 2 - 0.1, -d / 2 + 0.1), (w / 2 - 0.1, d / 2 - 0.1), (-w / 2 + 0.1, -d / 2 + 0.1)):
        cyl((c.x + dx, c.y + dy, 1.0), 0.09, 2.0, M['woodDark'], verts=8)
    hip(c, w + 1.0, d + 1.0, 1.5, M['thatch'], 1.95)
    f = c - BACK * 0.2 + RIGHT * 0.5
    for k in range(3):
        a = k * math.tau / 3
        ball((f.x + 0.38 * math.cos(a), f.y + 0.38 * math.sin(a), 0.18), (0.22, 0.22, 0.2), M['stone'], sub=1)
    ball((f.x, f.y, 0.35), (0.12, 0.12, 0.1), M['fire'], sub=1)
    ball((f.x, f.y, 0.62), (0.42, 0.42, 0.32), M['pot'], sub=3)
    for k in range(4):
        rod((f.x + 0.9, f.y - 0.6 + k * 0.12, 0.08), (f.x + 1.8, f.y - 0.4 + k * 0.12, 0.08), 0.06, M['wood'], verts=6)

def place_festival(c):
    cyl((c.x, c.y, 0.015), 3.8, 0.03, M['swept'], verts=40)
    b = c - RIGHT * 1.8 + BACK * 0.4
    for i in range(4):
        for j in range(2):
            p = b + RIGHT * (i * 0.7 - 1.05) + BACK * (j * 0.7)
            cyl((p.x, p.y, 1.3), 0.07, 2.6, M['woodDark'], verts=6)
    for z in (0.9, 1.6, 2.3):
        for j in range(2):
            a = b + RIGHT * -1.1 + BACK * (j * 0.7); e = b + RIGHT * 1.1 + BACK * (j * 0.7)
            rod((a.x, a.y, z), (e.x, e.y, z), 0.045, M['wood'], verts=6)
            for k in range(5):
                q = a + (e - a) * ((k + 0.5) / 5)
                ball((q.x, q.y, z - 0.3), (0.12, 0.12, 0.28), M['yam'], sub=2)
    d = c + RIGHT * 1.4 - BACK * 0.3
    cyl((d.x, d.y, 0.45), 0.36, 0.9, mat('Drum', '#7a4a2a', vary=0.1), r2=0.3, verts=16)
    cyl((d.x, d.y, 0.91), 0.37, 0.03, M['skin'], verts=16)
    e = d + RIGHT * 0.8
    cyl((e.x, e.y, 0.32), 0.26, 0.64, mat('Drum2', '#8a5a35', vary=0.1), r2=0.22, verts=16)
    cyl((e.x, e.y, 0.65), 0.27, 0.03, M['skin'], verts=16)
    p1 = c - RIGHT * 3.4 - BACK * 0.6; p2 = c + RIGHT * 3.4 - BACK * 0.6
    for p in (p1, p2):
        cyl((p.x, p.y, 1.7), 0.07, 3.4, M['woodDark'], verts=6)
    prev = None
    for k in range(15):
        t = k / 14
        q = p1 + (p2 - p1) * t
        z = 3.3 - 0.7 * math.sin(math.pi * t)
        pt = Vector((q.x, q.y, z))
        if prev is not None:
            rod(prev, pt, 0.015, M['door'], verts=4)
        if 0 < k < 14:
            side = (p2 - p1).normalized() * 0.16
            mesh_obj('Flag', [tuple(pt - side), tuple(pt + side), (pt.x, pt.y, pt.z - 0.42)], [(0, 1, 2)],
                     [M['red'], M['gold'], M['leaf']][k % 3], solid=0.02)
        prev = pt

# ── Build the scene ──────────────────────────────────────────────────────────
use('Ground')
bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, 0))
GROUND = link(bpy.context.object, M['ground'])
EDGE = ribbon(ROAD3D, 2.1, 0.01, M['dustEdge'], 'RoadEdge')
ROAD = ribbon(ROAD3D, 1.7, 0.025, M['dust'], 'Road')
# Stepping stones scattered along the path edges (top-down town reference)
for i in range(2, len(ROAD3D) - 2, 2):
    a, b = ROAD3D[i - 1], ROAD3D[i + 1]
    t = (b - a); t.z = 0
    if t.length < 1e-6:
        continue
    t.normalize(); n = Vector((-t.y, t.x, 0))
    side = 1 if (i // 2) % 2 else -1
    q = ROAD3D[i] + n * side * random.uniform(1.05, 1.25)
    ob = ball((q.x, q.y, 0.03), (random.uniform(0.16, 0.26), random.uniform(0.12, 0.2), 0.06), M['stone'], sub=1)
    ob.rotation_euler = (0, 0, random.uniform(0, 3.1))

PLACES = [  # id, road plan stand point, builder, depth behind the road, hosts (right, back offsets in world units, look, flip)
    ('ig-square', (150, 606), place_square, 3.4, [(1.6, 0.6, 'chidi', True)]),
    ('ig-obi', (420, 604), place_obi, 3.3, [(2.0, -0.2, 'elder', True)]),
    ('ig-compound', (700, 600), place_school_market, 3.9, [(-2.0, 0.0, 'ada', False), (-2.6, 0.1, 'child', False)]),
    ('ig-shop', (760, 430), place_shop, 2.9, [(2.0, -0.2, 'emeka', True)]),
    ('ig-market', (480, 428), place_market, 3.0, [(-1.2, -0.2, 'ngozi', False)]),
    ('ig-kitchen', (300, 262), place_kitchen, 3.0, [(-1.0, -0.6, 'nne', False)]),
    ('ig-festival', (720, 256), place_festival, 3.0, [(0.2, -0.5, 'drummer', False), (2.6, -0.4, 'ada', True)]),
]
layout = {'size': [W, H], 'ground': '/world/igbo/ground.webp', 'personScale': 0.64,
          'road': [[round(p.x, 1), round(p.y, 1)] for p in ROAD2D], 'places': {}}
ZONES = []   # (center, radius) kept clear of decoration
for pid, plan_pt, builder, depth, hosts in PLACES:
    ri = min(range(len(ROAD2D)), key=lambda i: (ROAD2D[i] - Vector(plan_pt)).length)
    stand = ROAD3D[ri]
    centre = stand + BACK * depth
    use('P_' + pid)
    if builder is place_school_market:
        # keep the shared random sequence exactly as it was with the old family compound, so the places built after
        # this one (shop, market, kitchen, festival) still match their rendered pictures: build the new place with
        # its own randomness, then replay the old builder in a throwaway collection and delete it.
        st = random.getstate(); random.seed(31); builder(centre); random.setstate(st)
        use('TMP_old'); place_compound(centre)
        for ob in list(COLLS['TMP_old'].all_objects):
            bpy.data.objects.remove(ob, do_unlink=True)
        use('P_' + pid)
    else:
        builder(centre)
    ZONES.append((centre, 4.2))
    layout['places'][pid] = {
        'roadIndex': ri,
        'hosts': [dict(zip(('x', 'y'), to_screen(stand + RIGHT * r + BACK * b)), look=look, flip=fl) for r, b, look, fl in hosts],
    }

# Background village: homes, yam farm, palms, bushes - kept off the road and the places.
use('Decor')
def free(p, pad=0.0):
    return not near_road(p, 2.6 + pad) and all((p - c).length > r + pad for c, r in ZONES)

homes = [(90, 150, 'thatch', 'mud'), (300, 120, 'zinc', 'plaster'), (520, 140, 'zinc', 'teal'), (880, 120, 'thatch', 'mud'),
         (980, 380, 'zinc', 'plaster'), (40, 520, 'zinc', 'mud'), (600, 330, 'thatch', 'mud'), (980, 620, 'zinc', 'teal'),
         (200, 40, 'zinc', 'mud'), (420, 30, 'thatch', 'plaster'), (780, 60, 'zinc', 'mud'), (980, 40, 'zinc', 'plaster'),
         (40, 380, 'thatch', 'mud'), (340, 340, 'zinc', 'teal'), (870, 330, 'thatch', 'plaster')]
HOME_KINDS = ['round', 'brick', 'shack', 'adobe', 'plain']
for u, v, roof, wall in homes:
    p = ground_at(u, v)
    if free(p, 1.0):
        kind = HOME_KINDS[len(ZONES) % len(HOME_KINDS)]
        if kind == 'round':
            round_hut(p)
        elif kind == 'adobe':
            adobe_house(p)
        elif kind == 'shack':
            shack(p)
        elif kind == 'brick':
            house(p, random.uniform(2.6, 3.0), random.uniform(2.0, 2.3), 1.9, M['brick'], roof='tile')
        else:
            house(p, random.uniform(2.6, 3.2), random.uniform(2.0, 2.4), 1.9, M[wall], roof=roof)
        ZONES.append((p, 2.8))

# yam farm: rows of mounds with stakes, top centre
for i in range(5):
    for j in range(7):
        p = ground_at(640, 70) + RIGHT * (j * 1.0 - 3) + BACK * (i * 1.0 - 2)
        if free(p):
            ball((p.x, p.y, 0.05), (0.42, 0.42, 0.3), M['mound'], sub=2)
            rod((p.x, p.y, 0.2), (p.x + 0.05, p.y, 1.1), 0.025, M['wood'], verts=4)
            ball((p.x + 0.05, p.y, 0.95), (0.16, 0.16, 0.2), M['leaf'], sub=1)

palms = [(40, 330), (200, 60), (420, 40), (760, 40), (960, 220), (30, 600), (600, 520), (300, 520), (880, 510),
         (230, 330), (980, 470), (150, 200), (440, 200), (980, 60), (60, 60), (330, 370), (640, 350), (840, 330),
         (560, 200), (40, 430)]
for u, v in palms:
    p = ground_at(u, v)
    if free(p, -0.6):
        if random.random() < 0.35:
            palm(p, random.uniform(0.85, 1.15), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)))
        else:
            round_tree(p, random.uniform(0.85, 1.2))
def plantain(p, s=1.0):
    cyl((p.x, p.y, 0.9 * s), 0.12 * s, 1.8 * s, mat('Plantain', '#6f7f3a', vary=0.15), r2=0.09 * s, verts=8)
    for k in range(6):
        a = k / 6 * math.tau + random.uniform(-0.3, 0.3)
        dvec = Vector((math.cos(a), math.sin(a), 0)); side = Vector((-dvec.y, dvec.x, 0))
        base = Vector((p.x, p.y, 1.7 * s))
        verts, faces = [], []
        for j in range(6):
            u = j / 5
            ctr = base + dvec * 1.3 * s * u + Vector((0, 0, (0.7 * u - 0.9 * u * u) * s))
            wdt = (0.32 * math.sin(math.pi * min(1, u * 1.05)) + 0.02) * s
            verts += [tuple(ctr + side * wdt), tuple(ctr - side * wdt)]
            if j:
                q = 2 * j
                faces.append((q - 2, q - 1, q + 1, q))
        mesh_obj('PlantainLeaf', verts, faces, mat('PlantainLeaf', '#5f8a3a', vary=0.2, scale=3), solid=0.02)

def tufts(p, n=6):
    for k in range(n):
        q = p + Vector((random.uniform(-0.8, 0.8), random.uniform(-0.8, 0.8), 0))
        cyl((q.x, q.y, 0.18), 0.12, 0.36, mat('Tuft', '#8c8a3e', vary=0.2), r2=0.0, verts=5)

def udu(p):
    ball((p.x, p.y, 0.3), (0.3, 0.3, 0.3), mat('Clay', '#9a4f2c', rough=0.7, vary=0.1), sub=2)
    cyl((p.x, p.y, 0.62), 0.1, 0.12, mat('Clay', '#9a4f2c'), verts=10)

def fence(a, b):
    a, b = Vector(a), Vector(b)
    n = max(2, int((b - a).length / 0.3))
    for k in range(n + 1):
        q = a + (b - a) * (k / n)
        cyl((q.x, q.y, 0.45), 0.05, 0.9 + random.uniform(-0.08, 0.08), mat('Bamboo', '#b49a5a', vary=0.15), verts=6)
    for z in (0.35, 0.7):
        rod((a.x, a.y, z), (b.x, b.y, z), 0.035, M['wood'], verts=5)

for u, v in [(130, 120), (330, 160), (930, 160), (60, 470), (960, 330), (180, 300), (880, 400), (540, 250), (250, 470), (640, 470)]:
    p = ground_at(u, v)
    if free(p, -1.0):
        plantain(p, random.uniform(0.8, 1.1))
for u, v in [(70, 200), (320, 90), (560, 120), (840, 140), (1000, 420), (20, 560), (650, 300)]:
    p = ground_at(u, v)
    if free(p, -1.2):
        udu(p)
for u, v in [(260, 60), (480, 60), (900, 80), (120, 380), (420, 330), (760, 340), (980, 270), (620, 560), (330, 590), (900, 560),
             (200, 520), (520, 520), (60, 280), (700, 160), (400, 160)]:
    p = ground_at(u, v)
    if free(p, -1.2):
        tufts(p)
for (u0, v0), (u1, v1) in [((220, 160), (380, 175)), ((440, 165), (590, 175)), ((800, 150), (960, 160))]:
    a, b = ground_at(u0, v0), ground_at(u1, v1)
    if free(a, -1.0) and free(b, -1.0):
        fence(a, b)
for u, v in [(250, 590), (560, 610), (820, 620), (120, 470), (380, 340), (690, 345), (900, 300), (180, 120), (750, 200), (470, 90)]:
    p = ground_at(u, v)
    if free(p, -0.8):
        bush(p, random.uniform(0.7, 1.1))

for k in range(260):
    p = ground_at(random.uniform(0, W), random.uniform(0, H))
    if free(p, -1.5):
        ob = ball((p.x, p.y, 0.02), (random.uniform(0.06, 0.16), random.uniform(0.05, 0.12), 0.05), M['stone'], sub=1)
        ob.rotation_euler = (0, 0, random.uniform(0, 3))

# ── Light + render settings ──────────────────────────────────────────────────
sun_data = bpy.data.lights.new('Sun', 'SUN'); sun_data.energy = 4.6; sun_data.angle = math.radians(3)
sun_data.color = (1.0, 0.86, 0.68)
sun = bpy.data.objects.new('Sun', sun_data); scene.collection.objects.link(sun)
sun.rotation_euler = Vector((0.35, 0.7, -0.95)).to_track_quat('-Z', 'Y').to_euler()
world = bpy.data.worlds.new('World'); world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (*lin('#c9d6e6'), 1)
world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.7
scene.world = world

scene.render.engine = 'CYCLES'
scene.cycles.samples = 96
scene.cycles.use_denoising = True
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    for kind in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI'):
        try:
            prefs.compute_device_type = kind
            prefs.get_devices()
            if any(d.type == kind for d in prefs.devices):
                for d in prefs.devices:
                    d.use = True
                scene.cycles.device = 'GPU'
                print('GPU:', kind)
                break
        except Exception:
            pass
except Exception as e:
    print('GPU setup skipped', e)
scene.view_settings.view_transform = 'Standard'
scene.view_settings.look = 'None'
scene.render.image_settings.file_format = 'WEBP'
scene.render.image_settings.quality = 86

FLAT = mat('CatcherFlat', '#d8b47c', vary=0)
ORIG = {ob.name: ob.data.materials[0] for ob in (GROUND, ROAD, EDGE)}
def show_only(names, catch=False):
    for n, c in COLLS.items():
        c.hide_render = n not in names
    for ob in (GROUND, ROAD, EDGE):
        ob.is_shadow_catcher = catch
        # a bumpy textured catcher records its own bump shading as "shadow" -> boxes around the cut-outs
        ob.data.materials[0] = FLAT if catch else ORIG[ob.name]

def render(path, transparent, border=None):
    scene.render.film_transparent = transparent
    scene.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    if border:
        scene.render.use_border = True; scene.render.use_crop_to_border = True
        (scene.render.border_min_x, scene.render.border_max_x,
         scene.render.border_min_y, scene.render.border_max_y) = border
    else:
        scene.render.use_border = False
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print('rendered', path)

def coll_bbox(c):
    xs, ys = [], []
    deps = bpy.context.evaluated_depsgraph_get()
    for ob in c.all_objects:
        ev = ob.evaluated_get(deps)
        for v in ev.to_mesh().vertices:
            co = world_to_camera_view(scene, cam, ev.matrix_world @ v.co)
            xs.append(co.x); ys.append(co.y)
        ev.to_mesh_clear()
    return min(xs), max(xs), min(ys), max(ys)

if ONLY in ('all', 'ground'):
    show_only({'Ground', 'Decor'})
    render(os.path.join(OUT, 'ground.webp'), False)

for pid, *_ in PLACES:
    x0, x1, y0, y1 = coll_bbox(COLLS['P_' + pid])
    # room for the shadow (falls right and a little up)
    x0, x1, y0, y1 = max(0, x0 - 0.012), min(1, x1 + 0.05), max(0, y0 - 0.012), min(1, y1 + 0.02)
    px, py = RES[0], RES[1]
    x0, x1 = math.floor(x0 * px) / px, math.ceil(x1 * px) / px
    y0, y1 = math.floor(y0 * py) / py, math.ceil(y1 * py) / py
    L = layout['places'][pid]
    L['img'] = {'href': f'/world/igbo/place_{pid}.webp', 'x': round(x0 * W, 2), 'y': round((1 - y1) * H, 2),
                'w': round((x1 - x0) * W, 2), 'h': round((y1 - y0) * H, 2)}
    L['top'] = round((1 - y1) * H, 1)
    if ONLY in ('all', pid):
        show_only({'Ground', 'P_' + pid}, catch=True)
        render(os.path.join(OUT, f'place_{pid}.webp'), True, (x0, x1, y0, y1))

with open(LAYOUT, 'w', encoding='utf-8') as f:
    json.dump(layout, f, indent=1)
print('layout ->', LAYOUT)
