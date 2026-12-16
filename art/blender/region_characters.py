# Afroslang region characters: one Sims-style figure per map region, each on a
# pedestal in the region's map colour.
#
#   blender -b -P region_characters.py -- <out_dir> [percent]
#
# Writes <out_dir>/lineup.webp (all five), <out_dir>/<region>.webp (each alone,
# transparent) and <out_dir>/region_characters.blend (open it in Blender).
# Style: stylised-realistic like The Sims (slightly large head, big eyes, smooth
# shading), built from smooth primitives + lathe-turned clothes; prints are
# procedural. Outfits are celebratory, everyday/festive dress of each region:
#   north   - hooded striped djellaba, babouche slippers
#   west    - ankara-print dress with a gele head-tie
#   central - kitenge-print shirt
#   east    - habesha kemis (white, woven tibeb border) with a netela shawl
#   south   - Basotho blanket and mokorotlo hat
import bpy, bmesh, math, os, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else 'characters_out')
PERCENT = int(argv[1]) if len(argv) > 1 else 100
POSE = argv[2] if len(argv) > 2 else 'stand'      # stand | cheer (arms up) | oops (hand to chin) | waveA / waveB (right hand up, two frames)
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ── Materials ────────────────────────────────────────────────────────────────
def lin(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

MATS = {}
def mat(name, h, rough=0.6, sss=0.0, emit=0.0, sheen=0.0):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(h), 1)
    b.inputs['Roughness'].default_value = rough
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (0.9, 0.35, 0.2)
        b.inputs['Subsurface Scale'].default_value = 0.02
    if sheen:
        b.inputs['Sheen Weight'].default_value = sheen
    if emit:
        b.inputs['Emission Color'].default_value = (*lin(h), 1); b.inputs['Emission Strength'].default_value = emit
    MATS[name] = m
    return m

def print_mat(name, kind, cols, scale=8.0, rough=0.75):
    """Procedural textile prints, in object space so each garment keeps its own pattern."""
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    b.inputs['Sheen Weight'].default_value = 0.3
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale, scale, scale)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
    els = ramp.color_ramp.elements
    els[0].position = 0.0; els[0].color = (*lin(cols[0]), 1)
    els[1].position = 1.0 / len(cols); els[1].color = (*lin(cols[1]), 1)
    for i, c in enumerate(cols[2:], start=2):
        e = els.new(i / len(cols)); e.color = (*lin(c), 1)
    if kind == 'ankara':          # bold circles in circles over wavy bands
        vor = nt.nodes.new('ShaderNodeTexVoronoi'); vor.feature = 'DISTANCE_TO_EDGE' if False else 'F1'
        wav = nt.nodes.new('ShaderNodeTexWave'); wav.inputs['Scale'].default_value = 0.6; wav.inputs['Distortion'].default_value = 4
        nt.links.new(mp.outputs['Vector'], vor.inputs['Vector']); nt.links.new(mp.outputs['Vector'], wav.inputs['Vector'])
        rings = nt.nodes.new('ShaderNodeMath'); rings.operation = 'FRACT'
        mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = 3.0
        nt.links.new(vor.outputs['Distance'], mul.inputs[0]); nt.links.new(mul.outputs['Value'], rings.inputs[0])
        mix = nt.nodes.new('ShaderNodeMath'); mix.operation = 'ADD'
        half = nt.nodes.new('ShaderNodeMath'); half.operation = 'MULTIPLY'; half.inputs[1].default_value = 0.5
        nt.links.new(rings.outputs['Value'], half.inputs[0])
        half2 = nt.nodes.new('ShaderNodeMath'); half2.operation = 'MULTIPLY'; half2.inputs[1].default_value = 0.5
        nt.links.new(wav.outputs['Fac'], half2.inputs[0])
        nt.links.new(half.outputs['Value'], mix.inputs[0]); nt.links.new(half2.outputs['Value'], mix.inputs[1])
        nt.links.new(mix.outputs['Value'], ramp.inputs['Fac'])
    elif kind == 'kitenge':       # repeating diamonds / checks
        chk = nt.nodes.new('ShaderNodeTexChecker'); chk.inputs['Scale'].default_value = 1.0
        rot = nt.nodes.new('ShaderNodeMapping'); rot.inputs['Rotation'].default_value = (0, 0, math.radians(45))
        nt.links.new(mp.outputs['Vector'], rot.inputs['Vector']); nt.links.new(rot.outputs['Vector'], chk.inputs['Vector'])
        vor = nt.nodes.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 2.0
        nt.links.new(mp.outputs['Vector'], vor.inputs['Vector'])
        add = nt.nodes.new('ShaderNodeMath'); add.operation = 'ADD'
        a1 = nt.nodes.new('ShaderNodeMath'); a1.operation = 'MULTIPLY'; a1.inputs[1].default_value = 0.6
        a2 = nt.nodes.new('ShaderNodeMath'); a2.operation = 'MULTIPLY'; a2.inputs[1].default_value = 0.4
        nt.links.new(chk.outputs['Fac'], a1.inputs[0]); nt.links.new(vor.outputs['Distance'], a2.inputs[0])
        nt.links.new(a1.outputs['Value'], add.inputs[0]); nt.links.new(a2.outputs['Value'], add.inputs[1])
        nt.links.new(add.outputs['Value'], ramp.inputs['Fac'])
    elif kind == 'stripes':       # vertical stripes (djellaba)
        sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(mp.outputs['Vector'], sep.inputs['Vector'])
        fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'FRACT'
        nt.links.new(sep.outputs['X'], fr.inputs[0]); nt.links.new(fr.outputs['Value'], ramp.inputs['Fac'])
    elif kind == 'blanket':       # Basotho blanket: bands of motifs (z bands x checker)
        sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(mp.outputs['Vector'], sep.inputs['Vector'])
        band = nt.nodes.new('ShaderNodeMath'); band.operation = 'FRACT'
        nt.links.new(sep.outputs['Z'], band.inputs[0])
        chk = nt.nodes.new('ShaderNodeTexChecker'); chk.inputs['Scale'].default_value = 1.5
        rot = nt.nodes.new('ShaderNodeMapping'); rot.inputs['Rotation'].default_value = (0, 0, math.radians(45))
        nt.links.new(mp.outputs['Vector'], rot.inputs['Vector']); nt.links.new(rot.outputs['Vector'], chk.inputs['Vector'])
        gt = nt.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0.72
        nt.links.new(band.outputs['Value'], gt.inputs[0])
        mm = nt.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'
        nt.links.new(gt.outputs['Value'], mm.inputs[0]); nt.links.new(chk.outputs['Fac'], mm.inputs[1])
        add = nt.nodes.new('ShaderNodeMath'); add.operation = 'ADD'
        a2 = nt.nodes.new('ShaderNodeMath'); a2.operation = 'MULTIPLY'; a2.inputs[1].default_value = 0.34
        nt.links.new(gt.outputs['Value'], a2.inputs[0])
        nt.links.new(mm.outputs['Value'], add.inputs[0]); nt.links.new(a2.outputs['Value'], add.inputs[1])
        nt.links.new(add.outputs['Value'], ramp.inputs['Fac'])
    elif kind == 'tibeb':         # woven border: small zig-zag diamonds in bands
        sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(mp.outputs['Vector'], sep.inputs['Vector'])
        ang = nt.nodes.new('ShaderNodeMath'); ang.operation = 'ARCTAN2'
        nt.links.new(sep.outputs['Y'], ang.inputs[0]); nt.links.new(sep.outputs['X'], ang.inputs[1])
        k = nt.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = 6.0
        nt.links.new(ang.outputs['Value'], k.inputs[0])
        tri = nt.nodes.new('ShaderNodeMath'); tri.operation = 'PINGPONG'; tri.inputs[1].default_value = 0.5
        nt.links.new(k.outputs['Value'], tri.inputs[0])
        add = nt.nodes.new('ShaderNodeMath'); add.operation = 'ADD'
        nt.links.new(tri.outputs['Value'], add.inputs[0]); nt.links.new(sep.outputs['Z'], add.inputs[1])
        fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'FRACT'
        nt.links.new(add.outputs['Value'], fr.inputs[0]); nt.links.new(fr.outputs['Value'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    MATS[name] = m
    return m

# ── Shapes ───────────────────────────────────────────────────────────────────
COLL = {}
CUR = ['Scene']
def link(ob, m=None, sub=0, smooth=True):
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    if CUR[0] not in COLL:
        COLL[CUR[0]] = bpy.data.collections.new(CUR[0]); scene.collection.children.link(COLL[CUR[0]])
    COLL[CUR[0]].objects.link(ob)
    if m is not None:
        ob.data.materials.append(m)
    if sub:
        md = ob.modifiers.new('Sub', 'SUBSURF'); md.levels = sub; md.render_levels = sub
    if smooth and ob.type == 'MESH':
        for p in ob.data.polygons:
            p.use_smooth = True
    return ob

def ball(c, s, m, sub=1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=1, location=c)
    ob = bpy.context.object; ob.scale = s
    return link(ob, m, sub)

def tube(a, b, r1, r2, m, verts=16, sub=1):
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=d.length, location=(a + b) / 2)
    ob = bpy.context.object
    ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return link(ob, m, sub)

def lathe(profile, m, c=(0, 0, 0), sx=1.0, sy=1.0, seg=40, sub=1, open_back=None, name='Lathe'):
    """Turn a (radius, z) profile around Z. sx/sy squash it into an oval (bodies are thinner front-to-back).
    open_back = (from_angle, to_angle) in degrees leaves a gap (e.g. an open-front shawl)."""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    rings = []
    angs = [i * 360 / seg for i in range(seg)]
    if open_back:
        a0, a1 = open_back
        angs = [a0 + (a1 - a0) * i / (seg - 1) for i in range(seg)]
    for r, z in profile:
        ring = []
        for a in angs:
            t = math.radians(a)
            ring.append(bm.verts.new((c[0] + r * sx * math.sin(t), c[1] - r * sy * math.cos(t), c[2] + z)))
        rings.append(ring)
    n = len(angs)
    for i in range(len(rings) - 1):
        for j in range(n if not open_back else n - 1):
            k = (j + 1) % n
            bm.faces.new((rings[i][j], rings[i][k], rings[i + 1][k], rings[i + 1][j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); scene.collection.objects.link(ob)
    if open_back:
        s = ob.modifiers.new('Solid', 'SOLIDIFY'); s.thickness = 0.012
    return link(ob, m, sub)

# ── A body (Sims-like proportions: ~6.5 heads tall, head a little large) ─────
SKIN = {
    'north': '#a8714f', 'west': '#5a3524', 'central': '#4a2b1d', 'east': '#7a4a30', 'south': '#5e3826',
}
def head(c, skin, female, region):
    x, y, z = c
    S = mat(f'Skin_{region}', SKIN[region], rough=0.45, sss=0.12)
    ball((x, y, z), (0.15, 0.142, 0.172), S, sub=2)                         # skull + face
    ball((x, y - 0.035, z - 0.075), (0.11, 0.1, 0.08), S, sub=2)            # jaw / chin
    ball((x, y - 0.148, z - 0.012), (0.024, 0.022, 0.03), S, sub=2)         # nose
    for sx in (-1, 1):
        ball((x + sx * 0.148, y + 0.005, z), (0.022, 0.03, 0.045), S, sub=1)  # ears
        ex = x + sx * 0.058
        ball((ex, y - 0.121, z + 0.026), (0.03, 0.018, 0.022), mat('EyeWhite', '#f4efe8', rough=0.2), sub=2)
        ball((ex, y - 0.136, z + 0.025), (0.019, 0.008, 0.02), mat('Iris', '#3b2314', rough=0.1), sub=2)
        ball((ex + 0.007, y - 0.147, z + 0.036), (0.006, 0.003, 0.006), mat('Glint', '#ffffff', rough=0.0, emit=2.0), sub=1)
        brow = ball((ex, y - 0.127, z + 0.068), (0.034, 0.01, 0.008), mat('Brow', '#1c120c'), sub=1)
        brow.rotation_euler = (0, sx * math.radians(10 if female else 7), 0)   # outer ends down = friendly, not angry
        if female:                                                          # lashes
            ball((ex + sx * 0.026, y - 0.13, z + 0.046), (0.012, 0.004, 0.004), mat('Brow', '#1c120c'), sub=1)
    lip = mat(f'Lip_{region}', '#7a3a32' if female else '#5c3027', rough=0.35)
    ball((x, y - 0.133, z - 0.072), (0.036, 0.012, 0.009), lip, sub=2)
    ball((x, y - 0.131, z - 0.086), (0.03, 0.012, 0.01), lip, sub=2)
    for sx in (-1, 1):                                                      # smile: lifted mouth corners + cheeks
        c = ball((x + sx * 0.04, y - 0.127, z - 0.07), (0.012, 0.008, 0.005), lip, sub=1)
        c.rotation_euler = (0, sx * math.radians(-35), 0)
        ball((x + sx * 0.07, y - 0.105, z - 0.03), (0.038, 0.03, 0.03), S, sub=2)
    return S

def skin_chain(name, pts, edges, radii, m, sub=2):
    """One smooth mesh grown from a skeleton (Skin modifier): limbs flow into the body with no seams."""
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in pts], edges, [])
    ob = bpy.data.objects.new(name, me); scene.collection.objects.link(ob)
    link(ob, m, 0, smooth=False)
    sk = ob.modifiers.new('Skin', 'SKIN'); sk.use_smooth_shade = True
    sv = ob.data.skin_vertices[0].data
    for i, r in enumerate(radii):
        sv[i].radius = r if isinstance(r, tuple) else (r, r * 0.86)
    sv[0].use_root = True
    sd = ob.modifiers.new('Sub', 'SUBSURF'); sd.levels = sub; sd.render_levels = sub
    return ob

def skeleton(x, female):
    """Joint positions + radii for a standing figure (front = -Y). Returns points, edges, radii, named indexes."""
    sh = 0.185 if female else 0.205
    P, R, E, N = [], [], [], {}
    def add(name, p, r, parent=None):
        N[name] = len(P); P.append((x + p[0], p[1], p[2])); R.append(r)
        if parent is not None:
            E.append((N[parent], N[name]))
    add('pelvis', (0, 0, 0.95), (0.15, 0.12) if female else (0.14, 0.11))
    add('waist', (0, 0, 1.15), (0.12, 0.1) if female else (0.13, 0.1), 'pelvis')
    add('chest', (0, 0, 1.36), (0.15, 0.115) if female else (0.165, 0.12), 'waist')
    add('neck0', (0, 0, 1.53), (0.07, 0.065), 'chest')
    add('neck1', (0, 0, 1.68), (0.055, 0.055), 'neck0')
    for side, sx in (('L', -1), ('R', 1)):
        add('sh' + side, (sx * sh, 0, 1.47), (0.06, 0.06), 'chest')
        lifted = (POSE == 'danceA' and side == 'L') or (POSE == 'danceB' and side == 'R')
        if POSE in ('danceA', 'danceB'):                      # Atilogwu step: one arm high, the other out, knee up
            if lifted:
                el, wr, hd = (sx * (sh + 0.16), -0.03, 1.68), (sx * (sh + 0.1), -0.06, 1.93), (sx * (sh + 0.08), -0.07, 2.02)
            else:
                el, wr, hd = (sx * (sh + 0.24), -0.02, 1.36), (sx * (sh + 0.45), -0.05, 1.3), (sx * (sh + 0.53), -0.06, 1.28)
        elif POSE == 'cheer':                                 # both arms up, a little forward
            el, wr, hd = (sx * (sh + 0.17), -0.04, 1.66), (sx * (sh + 0.15), -0.07, 1.9), (sx * (sh + 0.14), -0.08, 1.99)
        elif POSE in ('waveA', 'waveB') and side == 'R':      # hello wave: forearm up beside the head, hand swings out / in
            out = 0.2 if POSE == 'waveA' else 0.08
            el, wr, hd = (sx * (sh + 0.2), -0.04, 1.44), (sx * (sh + out + 0.04), -0.07, 1.74), (sx * (sh + out + 0.06), -0.08, 1.84)
        elif POSE == 'oops' and side == 'R':                  # right hand to the chin, thinking
            el, wr, hd = (sx * (sh + 0.04), -0.16, 1.24), (sx * 0.07, -0.2, 1.6), (sx * 0.03, -0.19, 1.68)
        else:
            el, wr, hd = (sx * (sh + 0.06), 0.01, 1.2), (sx * (sh + 0.09), -0.005, 0.99), (sx * (sh + 0.1), -0.015, 0.89)
        add('el' + side, el, (0.045, 0.045), 'sh' + side)
        add('wr' + side, wr, (0.036, 0.034), 'el' + side)
        add('hd' + side, hd, (0.04, 0.026), 'wr' + side)
        add('hp' + side, (sx * 0.09, 0, 0.88), (0.085, 0.08), 'pelvis')
        lifted = (POSE == 'danceA' and side == 'R') or (POSE == 'danceB' and side == 'L')   # leg opposite the high arm
        if lifted:
            add('kn' + side, (sx * 0.11, -0.3, 0.66), (0.058, 0.058), 'hp' + side)
            add('an' + side, (sx * 0.12, -0.12, 0.33), (0.043, 0.043), 'kn' + side)
        else:
            add('kn' + side, (sx * 0.09, -0.005, 0.5), (0.058, 0.058), 'hp' + side)
            add('an' + side, (sx * 0.093, 0.0, 0.1), (0.043, 0.043), 'kn' + side)
    return P, E, R, N

def sub_chain(P, R, N, names, grow, name, m, x):
    """A clothing layer over part of the skeleton (sleeves, trousers): same joints, a little bigger."""
    idx = [N[n] for n in names]
    pts = [P[i] for i in idx]
    rad = [((R[i][0] if isinstance(R[i], tuple) else R[i]) + grow, (R[i][1] if isinstance(R[i], tuple) else R[i]) + grow) for i in idx]
    edges = [(k - 1, k) for k in range(1, len(idx))]
    return skin_chain(name, pts, edges, rad, m)

def body(region, female, top_mat, sleeve_mat=None, legs_mat=None, shoe_mat=None, short_sleeve=False, x=0.0, sleeves=True):
    """Skin body as one mesh + optional sleeves / trousers / shoes. Torso garments come from each outfit."""
    S = mat(f'Skin_{region}', SKIN[region], rough=0.45, sss=0.12)
    P, E, R, N = skeleton(x, female)
    skin_chain(f'Body_{region}', P, E, R, S)
    for side in ('L', 'R'):
        if sleeves:
            names = ['chest', 'sh' + side, 'el' + side] if short_sleeve else ['chest', 'sh' + side, 'el' + side, 'wr' + side]
            if short_sleeve:
                P2 = list(P); mid = tuple((a + b) / 2 for a, b in zip(P[N['sh' + side]], P[N['el' + side]]))
                P2[N['el' + side]] = mid
                sub_chain(P2, R, N, names, 0.018, f'Sleeve{side}_{region}', sleeve_mat or top_mat, x)
            else:
                sub_chain(P, R, N, names, 0.014, f'Sleeve{side}_{region}', sleeve_mat or top_mat, x)
        if legs_mat is not None:
            sub_chain(P, R, N, ['pelvis', 'hp' + side, 'kn' + side, 'an' + side], 0.014, f'Leg{side}_{region}', legs_mat, x)
        if shoe_mat is not None:
            ax, ay, az = P[N['an' + side]]
            ball((ax, ay - 0.045, az - 0.055), (0.052, 0.1, 0.048), shoe_mat, sub=2)

def hair_short(x, z, col, lumpy=0.006):
    ob = ball((x, 0.03, z + 0.075), (0.156, 0.15, 0.12), mat('HairS_' + col, col, rough=0.85), sub=2)
    tex = bpy.data.textures.new('curl', 'CLOUDS'); tex.noise_scale = 0.02
    d = ob.modifiers.new('Curl', 'DISPLACE'); d.texture = tex; d.strength = lumpy
    # clip the hairline: push the front-lower part back inside the face
    return ob

def pedestal(x, region_col, region):
    m = mat(f'Ped_{region}', region_col, rough=0.35)
    tube((x, 0, 0.0), (x, 0, -0.08), 0.42, 0.42, m, verts=48, sub=0).modifiers.new('Bevel', 'BEVEL').width = 0.02
    tube((x, 0, -0.08), (x, 0, -0.16), 0.46, 0.46, mat('PedBase', '#ffffff', rough=0.3), verts=48, sub=0)

# ── The five characters ──────────────────────────────────────────────────────
REGION_COL = {'north': '#e5232b', 'west': '#1f9a3a', 'central': '#2b7fe0', 'east': '#c85ad0', 'south': '#f6a81c'}

def char_north(x):
    """North Africa: man in a hooded striped djellaba, babouche slippers, short beard."""
    r = 'north'
    robe = print_mat('Djellaba', 'stripes', ['#e9dcc4', '#e9dcc4', '#8a5a3c', '#e9dcc4', '#c8a070'], scale=14)
    body(r, False, robe, shoe_mat=mat('Babouche', '#e8b631', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.16, 1.56), (0.23, 1.48), (0.22, 1.3), (0.21, 1.1), (0.23, 0.8), (0.27, 0.4), (0.3, 0.03), (0.0, 0.03)],
          robe, (x, 0, 0), sy=0.72)
    ball((x, 0.12, 1.46), (0.15, 0.08, 0.16), robe, sub=2)                         # hood folded on the back
    tube((x, 0.17, 1.38), (x, 0.2, 1.22), 0.05, 0.0, robe)                         # hood point
    head((x, 0, 1.8), SKIN[r], False, r)
    hair_short(x, 1.8, '#1e140e')
    beard = ball((x, -0.045, 1.71), (0.118, 0.105, 0.075), mat('Beard', '#1e140e', rough=0.9), sub=2)
    t = bpy.data.textures.new('bd', 'CLOUDS'); t.noise_scale = 0.015
    d = beard.modifiers.new('D', 'DISPLACE'); d.texture = t; d.strength = 0.006
    ball((x, -0.13, 1.725), (0.04, 0.012, 0.01), mat('Beard', '#1e140e'), sub=1)    # moustache

def char_west(x):
    """West Africa: woman in an ankara-print dress with puff sleeves and a gele head-tie."""
    r = 'west'
    ank = print_mat('Ankara', 'ankara', ['#f28a1d', '#16857a', '#f6c21c', '#7a1f4c', '#f28a1d'], scale=2.6)
    body(r, True, ank, short_sleeve=True, shoe_mat=mat('Sandal', '#b8864a', rough=0.5), x=x)
    for sx in (-1, 1):
        ball((x + sx * 0.2, 0, 1.47), (0.085, 0.08, 0.075), ank, sub=2)           # puff sleeves
    lathe([(0.05, 1.6), (0.13, 1.56), (0.19, 1.47), (0.2, 1.36), (0.16, 1.18), (0.17, 1.02), (0.22, 0.95),
           (0.2, 0.6), (0.21, 0.25), (0.25, 0.03), (0.0, 0.03)], ank, (x, 0, 0), sy=0.72)
    head((x, 0, 1.8), SKIN[r], True, r)
    hair_short(x, 1.8, '#140c08', lumpy=0.0)
    # gele: a tall folded head-tie with a fan of pleats at the back
    for i, (z, rr, tilt) in enumerate([(1.86, 0.17, 0), (1.92, 0.168, 6), (1.98, 0.155, -5), (2.03, 0.13, 4)]):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.04, location=(x, 0.01, z),
                                         rotation=(math.radians(tilt - 8), 0, math.radians(i * 20)))
        link(bpy.context.object, ank, 1)
    ball((x, 0.02, 2.0), (0.15, 0.14, 0.09), ank, sub=2)
    for k in range(7):                                                            # the pleated fan
        a = math.radians(-60 + k * 20)
        fan = ball((x + 0.13 * math.sin(a), 0.1 + 0.05 * math.cos(a), 2.05 + 0.02 * math.cos(a)),
                   (0.045, 0.02, 0.11), ank, sub=1)
        fan.rotation_euler = (math.radians(-25), math.radians(math.degrees(a) * 0.9), 0)
    for sx in (-1, 1):
        ball((x + sx * 0.15, -0.01, 1.72), (0.014, 0.014, 0.022), mat('Gold', '#e0a426', rough=0.2), sub=1)

def char_central(x):
    """Central Africa: man in a kitenge-print shirt and dark trousers."""
    r = 'central'
    kit = print_mat('Kitenge', 'kitenge', ['#1d4fb8', '#f6c21c', '#e9eef7', '#0e2a66'], scale=9)
    body(r, False, kit, short_sleeve=True, legs_mat=mat('Trousers', '#2a2a33', rough=0.8),
         shoe_mat=mat('Shoes', '#3a2416', rough=0.4), x=x)
    lathe([(0.06, 1.6), (0.16, 1.56), (0.235, 1.48), (0.22, 1.3), (0.2, 1.1), (0.21, 0.92), (0.22, 0.86), (0.0, 0.86)],
          kit, (x, 0, 0), sy=0.72)
    for k in range(4):                                                            # buttons
        ball((x, -0.165, 1.46 - k * 0.13), (0.011, 0.006, 0.011), mat('Button', '#f2e6cc', rough=0.3), sub=1)
    tube((x - 0.0, -0.11, 1.56), (x, -0.13, 1.5), 0.06, 0.03, kit)               # collar hint
    head((x, 0, 1.8), SKIN[r], False, r)
    hair_short(x, 1.8, '#120a06')

def char_east(x):
    """East Africa: woman in a habesha kemis (white with a woven tibeb border) and a netela shawl."""
    r = 'east'
    cotton = mat('Cotton', '#f6f2ea', rough=0.8, sheen=0.4)
    tib = print_mat('Tibeb', 'tibeb', ['#1f8a6a', '#e0a426', '#c8327a', '#f6f2ea'], scale=30)
    body(r, True, cotton, sleeve_mat=cotton, shoe_mat=mat('Sandal', '#b8864a', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.13, 1.56), (0.19, 1.47), (0.2, 1.36), (0.165, 1.18), (0.18, 1.0), (0.24, 0.6),
           (0.29, 0.25), (0.31, 0.03), (0.0, 0.03)], cotton, (x, 0, 0), sy=0.74)
    lathe([(0.296, 0.3), (0.305, 0.17), (0.318, 0.03)], tib, (x, 0, 0), sy=0.75, sub=1, name='Hem')   # border at the hem
    tube((x, -0.15, 1.42), (x, -0.205, 0.33), 0.03, 0.03, tib, verts=8)            # woven stripe down the front
    for sx in ((-1, 1) if POSE == 'stand' else ()):                             # woven cuffs (fixed at the resting wrist)
        tube((x + sx * 0.28, -0.005, 1.04), (x + sx * 0.29, -0.01, 0.99), 0.06, 0.058, tib)
    # netela: a light shawl over the shoulders, open at the front
    lathe([(0.17, 1.6), (0.25, 1.5), (0.27, 1.35), (0.27, 1.18)], cotton, (x, 0.015, 0), sy=0.78,
          open_back=(35, 325), sub=1, name='Netela')
    lathe([(0.272, 1.22), (0.272, 1.17)], tib, (x, 0.015, 0), sy=0.78, open_back=(35, 325), sub=1, name='NetelaBorder')
    head((x, 0, 1.8), SKIN[r], True, r)
    hair_short(x, 1.8, '#140c08', lumpy=0.0)
    ball((x, 0.09, 1.93), (0.095, 0.085, 0.08), mat('HairS_#140c08', '#140c08'), sub=2)   # low bun
    tube((x, -0.145, 1.4), (x, -0.15, 1.33), 0.006, 0.006, mat('Gold', '#e0a426', rough=0.2), verts=6)
    ball((x, -0.155, 1.33), (0.018, 0.006, 0.018), mat('Gold', '#e0a426', rough=0.2), sub=1)   # pendant

def char_south(x):
    """Southern Africa: man wrapped in a Basotho blanket, mokorotlo hat."""
    r = 'south'
    shirt = mat('ShirtSouth', '#e9e2d0', rough=0.8)
    blanket = print_mat('Blanket', 'blanket', ['#7a1f2a', '#7a1f2a', '#e0a426', '#1d3f78'], scale=6)
    body(r, False, shirt, legs_mat=mat('TrousersS', '#3b3226', rough=0.85), shoe_mat=mat('Boots', '#2a1c12', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.16, 1.56), (0.225, 1.48), (0.21, 1.3), (0.2, 1.1), (0.21, 0.92), (0.0, 0.92)], shirt, (x, 0, 0), sy=0.72)
    # the blanket: draped over both shoulders and pinned at the front, falling to the calves
    lathe([(0.12, 1.62), (0.25, 1.53), (0.31, 1.4), (0.31, 1.1), (0.3, 0.8), (0.3, 0.45)], blanket, (x, 0.01, 0), sy=0.8,
          open_back=(18, 342), sub=1, name='Blanket')
    ball((x - 0.04, -0.2, 1.47), (0.025, 0.012, 0.025), mat('Pin', '#c9c9c9', rough=0.2), sub=1)
    head((x, 0, 1.8), SKIN[r], False, r)
    hair_short(x, 1.8, '#120a06')
    # mokorotlo: conical woven hat with a band and the knob on top
    straw = print_mat('Straw', 'stripes', ['#d8b45e', '#c59a45', '#e4c578'], scale=40)
    lathe([(0.0, 2.24), (0.05, 2.17), (0.12, 2.05), (0.2, 1.92), (0.25, 1.88), (0.0, 1.88)], straw, (x, 0, 0), sy=1.0, name='Hat')
    lathe([(0.205, 1.935), (0.2, 1.905)], mat('HatBand', '#7a1f2a', rough=0.6), (x, 0, 0), name='HatBand')
    for k in range(4):                                                            # the knot on the top
        ball((x, 0, 2.24 + 0.03 * k), (0.03 - 0.004 * k, 0.03 - 0.004 * k, 0.02), straw, sub=1)

CHARS = [('north', char_north), ('west', char_west), ('central', char_central), ('east', char_east), ('south', char_south)]
GAP = 1.05
for i, (region, fn) in enumerate(CHARS):
    CUR[0] = region
    x = (i - 2) * GAP
    fn(x)
    pedestal(x, REGION_COL[region], region)

# ── Light, camera, render ───────────────────────────────────────────────────
def area(name, loc, energy, size, col):
    d = bpy.data.lights.new(name, 'AREA'); d.energy = energy; d.size = size; d.color = col
    ob = bpy.data.objects.new(name, d); scene.collection.objects.link(ob); ob.location = loc
    ob.rotation_euler = (Vector((0, 0, 1.2)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
area('Key', (-3.5, -5, 4.5), 1100, 4, (1.0, 0.92, 0.84))
area('Fill', (4.5, -4, 2.5), 450, 6, (0.9, 0.93, 1.0))
area('Face', (0, -6, 1.9), 250, 2, (1.0, 0.95, 0.9))
area('Rim', (0, 5, 4), 700, 3, (1.0, 0.85, 0.95))
world = bpy.data.worlds.new('W'); world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (*lin('#fde4f1'), 1)
world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.5
scene.world = world

cam_d = bpy.data.cameras.new('Cam'); cam_d.lens = 70
cam = bpy.data.objects.new('Cam', cam_d); scene.collection.objects.link(cam)
scene.camera = cam
scene.render.engine = 'CYCLES'
scene.cycles.samples = 96
scene.cycles.use_denoising = True
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    scene.cycles.device = 'GPU'
except Exception as e:
    print('GPU skipped', e)
scene.view_settings.view_transform = 'Standard'
scene.view_settings.exposure = 0.0
scene.render.film_transparent = True
scene.render.image_settings.file_format = 'WEBP'
scene.render.image_settings.color_mode = 'RGBA'
scene.render.image_settings.quality = 88
scene.render.resolution_percentage = PERCENT

def aim(target, dist, elev=8, yaw=-12):
    e, y = math.radians(elev), math.radians(yaw)
    cam.location = Vector(target) + Vector((math.sin(y) * math.cos(e), -math.cos(y) * math.cos(e), math.sin(e))) * dist
    cam.rotation_euler = (Vector(target) - cam.location).to_track_quat('-Z', 'Y').to_euler()

if POSE == 'stand':
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'region_characters.blend'))

# lineup (standing pose only)
scene.render.resolution_x, scene.render.resolution_y = 2400, 1100
if POSE != 'stand':
    scene.render.filepath = os.path.join(OUT, '_skip.webp')
aim((0, 0, 1.05), 14.5, elev=6, yaw=0)
if POSE == 'stand':
    scene.render.filepath = os.path.join(OUT, 'lineup.webp')
    bpy.ops.render.render(write_still=True)

# each alone
scene.render.resolution_x, scene.render.resolution_y = 700, 1100
for i, (region, _) in enumerate(CHARS):
    for name, c in COLL.items():
        c.hide_render = name != region
    x = (i - 2) * GAP
    aim((x, 0, 1.15), 6.0, elev=6, yaw=-14)
    scene.render.filepath = os.path.join(OUT, f'{region}.webp' if POSE == 'stand' else f'{region}_{POSE}.webp')
    bpy.ops.render.render(write_still=True)
print('done', OUT)
