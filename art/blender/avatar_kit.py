# Player character kit (user 12/08: "a plethora of character designs ... changing accessories at free will",
# "Africa friendly, dark skins / shades / complexion", art choice "A: Blender layered pixel sprites").
# Plan + research: notes/avatar-creator.md.
#
#   blender -b -P art/blender/avatar_kit.py -- <out_dir> [filter]
#
# Renders transparent 300 x 360 PNG layers, front view, all with the same camera so they stack:
#   body/<build>_<tone>.png          bare body + face, 2 builds (a, b) x 12 skin tones
#   <slot>/<id>[_<build>][_<col>].png  one garment / hair / accessory alone
# While an item renders, the body is a HOLDOUT: unseen but still hiding whatever is behind it, so a braid
# behind the neck or the back of a wrapper is cut away and the layer can be drawn over the body as it is.
# Draw order in the app: body > feet > bottom > top > neck > face > hair > head > held.
# filter = a slot ('hair') or an item id ('afro_m') to re-render just that.
# Then: python art/avatar_hd.py  (full-resolution layers; no pixel art since 12/11).
import sys, os, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else 'avatar_raw')
FILTER = argv[1] if len(argv) > 1 else None
SRC = open(os.path.join(HERE, 'region_characters.py'), encoding='utf-8').read()
HELPERS = SRC.split('# ── The five characters')[0]

# deep end first (notes/avatar-creator.md): t1 blue-black ... t12 fair
TONES = ['#2a1d18', '#33221a', '#3e2a1f', '#4a3021', '#5a3524', '#6b4329',
         '#7d4f31', '#95633d', '#a97a4c', '#b9895a', '#c99f74', '#dbb48c']
HAIR_COLS = {'black': '#120a06', 'brown': '#3a2214', 'burgundy': '#5c1a26', 'honey': '#a36a33', 'grey': '#bdb6ab'}
HEAD_K = 1.3                   # avatar head scale around the neck (faces need pixels), hair / head / face items follow
HEAD_PIVOT = (0.0, 0.0, 1.66)
BUILDS = ('a', 'b')            # a = broader shoulders, b = narrower shoulders + fuller hips (open to everyone)


def mix(h1, h2, t):
    a = [int(h1[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(h2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * t):02x}' for x, y in zip(a, b))


def grow_head(objs):
    import bpy
    from mathutils import Matrix, Vector
    bpy.context.view_layer.update()                       # new objects' matrix_world is stale until this
    p = Vector(HEAD_PIVOT)
    m = Matrix.Translation(p) @ Matrix.Scale(HEAD_K, 4) @ Matrix.Translation(-p)
    for o in objs:
        o.matrix_world = m @ o.matrix_world


def scene(build, tone='#4a3021'):
    """Fresh scene: helpers + the bare body of this build. Returns (g, body objects, skeleton)."""
    import bpy
    sys.argv = ['blender', '--', OUT, '100', 'stand']
    g = {'__name__': 'avatar_helpers'}
    exec(HELPERS, g)
    female = build == 'b'
    g['SKIN']['av'] = tone
    g['body']('av', female, None, sleeves=False)
    before = set(bpy.data.objects)
    g['head']((0, 0, 1.8), tone, female, 'av')
    grow_head([o for o in bpy.data.objects if o not in before])
    for o in list(bpy.data.objects):                      # no eye glints: at pixel size they read as white blobs
        if any(m and m.name == 'Glint' for m in o.data.materials if o.type == 'MESH'):
            bpy.data.objects.remove(o)
    lip = g['MATS']['Lip_av'].node_tree.nodes['Principled BSDF']
    lip.inputs['Base Color'].default_value = (*g['lin'](mix(tone, '#6e2f33', 0.45)), 1)
    brow = g['MATS']['Brow'].node_tree.nodes['Principled BSDF']
    brow.inputs['Base Color'].default_value = (*g['lin']('#120a06'), 1)
    body = [o for o in bpy.data.objects if o.type == 'MESH']
    P, E, R, N = g['skeleton'](0.0, female)
    return g, body, (P, R, N, female)


def render(name, holdout=()):
    import bpy
    from mathutils import Vector
    sc = bpy.context.scene
    for o in holdout:
        o.is_holdout = True
    def area(n, loc, e, size, col):
        d = bpy.data.lights.new(n, 'AREA'); d.energy = e; d.size = size; d.color = col
        ob = bpy.data.objects.new(n, d); sc.collection.objects.link(ob); ob.location = loc
        ob.rotation_euler = (Vector((0, 0, 1.1)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    area('Key', (-2.5, -3.5, 3.5), 520, 3, (1.0, 0.92, 0.82))      # same warm afternoon light as the villagers
    area('Fill', (3, -3, 2), 220, 4, (1.0, 0.93, 0.88))             # warm fill: dark skin never goes ashy
    area('Rim', (0, 3, 3), 300, 2, (1.0, 0.9, 0.8))
    w = bpy.data.worlds.new('W'); w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.35
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (1.0, 0.9, 0.8, 1)
    sc.world = w
    cd = bpy.data.cameras.new('Cam'); cd.type = 'ORTHO'; cd.ortho_scale = 2.62
    cam = bpy.data.objects.new('Cam', cd); sc.collection.objects.link(cam); sc.camera = cam
    target = Vector((0, 0, 1.2)); e = math.radians(6)
    cam.location = target + Vector((0, -math.cos(e), math.sin(e))) * 8
    cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 40; sc.cycles.use_denoising = True
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
        for d in prefs.devices:
            d.use = True
        sc.cycles.device = 'GPU'
    except Exception:
        pass
    sc.view_settings.view_transform = 'Standard'
    sc.render.film_transparent = True
    sc.render.resolution_x, sc.render.resolution_y = 400, 480
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGBA'
    path = os.path.join(OUT, name + '.png'); os.makedirs(os.path.dirname(path), exist_ok=True)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print('layer', name)


# ── garment helpers ─────────────────────────────────────────────────────────
def torso(g, sk, m, hem=0.88, flare=0.0, sy=0.74, name='Top', neck=None):
    P, R, N, female = sk
    if female:
        prof = [(0.05, 1.6), (0.13, 1.56), (0.2, 1.47), (0.2, 1.36), (0.18, 1.14), (0.205, 1.0)]
    else:
        prof = [(0.06, 1.6), (0.17, 1.56), (0.235, 1.47), (0.22, 1.28), (0.2, 1.05)]
    if neck:
        prof[0] = (neck, prof[0][1])
    last_r, last_z = prof[-1]
    if hem < last_z:
        hip = 0.22 if female else 0.215
        steps = 4
        for i in range(1, steps + 1):
            z = last_z + (hem - last_z) * i / steps
            prof.append((hip + flare * (i / steps) ** 1.5, z))
    else:
        prof = [p for p in prof if p[1] >= hem] + [(last_r, hem)]
    prof.append((0.0, prof[-1][1]))
    return g['lathe'](prof, m, (0, 0, 0), sy=sy, name=name)


def sleeves(g, sk, m, length='short', grow=0.018):
    P, R, N, female = sk
    for side in ('L', 'R'):
        if length == 'long':
            g['sub_chain'](P, R, N, ['chest', 'sh' + side, 'el' + side, 'wr' + side], grow - 0.004, 'Sl' + side, m, 0)
        else:
            P2 = list(P)
            k = 0.5 if length == 'short' else 1.0
            P2[N['el' + side]] = tuple(a + (b - a) * k for a, b in zip(P[N['sh' + side]], P[N['el' + side]]))
            g['sub_chain'](P2, R, N, ['chest', 'sh' + side, 'el' + side], grow, 'Sl' + side, m, 0)


def wide_sleeves(g, sk, m):
    """Agbada / kaftan: wide open sleeves, a flat bell from the shoulder to below the wrist."""
    P, R, N, female = sk
    for side, sx in (('L', -1), ('R', 1)):
        sh = P[N['sh' + side]]
        g['lathe']([(0.0, 1.5), (0.16, 1.44), (0.27, 1.1), (0.3, 0.72), (0.0, 0.72)], m, (sh[0] + sx * 0.14, -0.01, 0), sx=1.0, sy=0.32, name='Wing' + side)


def legs(g, sk, m, grow=0.014, to='an'):
    P, R, N, female = sk
    for side in ('L', 'R'):
        names = ['pelvis', 'hp' + side, 'kn' + side] + (['an' + side] if to == 'an' else [])
        P2 = list(P)
        if to == 'thigh':                                       # shorts: stop half way to the knee
            P2[N['kn' + side]] = tuple(a + (b - a) * 0.6 for a, b in zip(P[N['hp' + side]], P[N['kn' + side]]))
        g['sub_chain'](P2, R, N, names, grow, 'Leg' + side, m, 0)
    g['lathe']([(0.0, 1.06), (0.2, 1.06), (0.2, 0.86), (0.0, 0.86)], m, (0, 0, 0), sy=0.75, name='Waist')


def skirt(g, sk, m, hem=0.06, flare=0.06):
    P, R, N, female = sk
    top = 0.21 if female else 0.2
    prof = [(0.0, 1.08), (top, 1.08), (top + 0.02, 0.9)]
    for i in range(1, 4):
        z = 0.9 + (hem - 0.9) * i / 3
        prof.append((top + 0.025 + flare * i / 3, z))
    prof.append((0.0, hem))
    return g['lathe'](prof, m, (0, 0, 0), sy=0.76, name='Skirt')


def hand(sk, side='R'):
    P, R, N, female = sk
    return P[N['hd' + side]]


# ── hair (head centre (0, 0, 1.8); the face is at y -0.14; anything behind it is cut by the holdout) ─────
def hmat(g, col, sheen=0.0):
    return g['mat']('Hair' + col, col, rough=0.8 if not sheen else 0.45, sheen=sheen)


def coils(ob, strength=0.016, scale=0.03):
    import bpy
    tex = bpy.data.textures.new('coil', 'CLOUDS'); tex.noise_scale = scale; tex.noise_depth = 2
    d = ob.modifiers.new('Coil', 'DISPLACE'); d.texture = tex; d.strength = strength
    return ob


def cap(g, col, s=(0.156, 0.15, 0.12), lift=0.075, lumpy=0.006, m=None):
    ob = g['ball']((0, 0.03, 1.8 + lift), s, m or hmat(g, col), sub=2)
    return coils(ob, lumpy, 0.02)


def scalp_point(theta, az, r=0.155):
    """A point on the scalp: theta from straight up, az around (0 = front, 90 = the player's left side on screen right)."""
    t, a = math.radians(theta), math.radians(az)
    return (r * math.sin(t) * math.sin(a), 0.03 - r * math.sin(t) * math.cos(a), 1.875 + r * math.cos(t))


def h_waves(g, col):
    cap(g, col, (0.153, 0.147, 0.112), 0.07, 0.002, hmat(g, col, sheen=0.6))

def h_hightop(g, col):
    cap(g, col, (0.152, 0.146, 0.1), 0.06, 0.003)
    coils(g['lathe']([(0.0, 2.15), (0.13, 2.15), (0.148, 2.12), (0.152, 1.96), (0.14, 1.9), (0.0, 1.9)], hmat(g, col), (0, 0.03, 0), sy=0.95, name='Top'), 0.01)

def h_twa(g, col):
    cap(g, col, (0.165, 0.158, 0.135), 0.08, 0.016)

def h_afro(g, col, big=False):
    c, s = ((0, 0.12, 1.97), (0.31, 0.26, 0.28)) if big else ((0, 0.1, 1.93), (0.25, 0.21, 0.23))
    m = hmat(g, col)
    g['ball'](c, (s[0] * 0.9, s[1] * 0.9, s[2] * 0.9), m, sub=2)
    n = 90 if big else 70                       # clumps of coils on the surface: a bumpy, cloud-like edge
    gold = math.pi * (3 - math.sqrt(5))
    for k in range(n):
        y = 1 - 2 * (k + 0.5) / n; r = math.sqrt(1 - y * y); th = gold * k
        d = (r * math.cos(th), r * math.sin(th), y)
        if d[1] < -0.45 and d[2] < 0.6:            # keep the face clear: no clumps over the forehead / eyes
            continue
        rr = (0.07 if big else 0.06) * (0.85 + 0.3 * ((k * 37) % 10) / 10)
        coils(g['ball']((c[0] + d[0] * s[0] * 0.92, c[1] + d[1] * s[1] * 0.92, c[2] + d[2] * s[2] * 0.92), (rr, rr, rr), m, sub=1), 0.01, 0.02)

def h_puffs(g, col):
    cap(g, col, lumpy=0.008)
    for sx in (-1, 1):
        coils(g['ball']((sx * 0.15, 0.06, 2.0), (0.105, 0.095, 0.1), hmat(g, col), sub=3), 0.03, 0.05)

def h_bantu(g, col):
    cap(g, col, lumpy=0.003)
    for th, az in ((5, 0), (45, 60), (45, -60), (48, 140), (48, -140), (40, 0)):
        p = scalp_point(th, az, 0.165)
        g['ball'](p, (0.048, 0.048, 0.044), hmat(g, col), sub=2)
        q = scalp_point(th, az, 0.215)
        g['tube'](p, q, 0.03, 0.006, hmat(g, col), verts=10)

def h_cornrows(g, col):
    rows = g['print_mat']('Corn' + col, 'stripes', [col, mix(col, '#4a3020', 0.6)], scale=36)
    cap(g, col, (0.158, 0.152, 0.122), 0.075, 0.0, rows)

def h_braids(g, col, n=34, end_z=1.28, r=0.018, fulani=False):
    import bpy
    braid = g['print_mat']('Braid' + col, 'kitenge', [col, mix(col, '#000000', 0.35)], scale=60)
    cap(g, col, (0.158, 0.152, 0.122), 0.075, 0.0, braid)
    for k in range(n):
        az = 60 + (k / (n - 1)) * 240                        # sides and back, never in front of the face
        az = az if az <= 180 else az - 360
        p = scalp_point(70, az, 0.155)
        out = 0.2 + 0.05 * abs(math.sin(math.radians(az)))
        e = (out * math.sin(math.radians(az)) * 1.1, 0.04 - out * math.cos(math.radians(az)) * 0.5, end_z + 0.05 * (k % 3))
        g['tube'](p, e, r, r * 0.8, braid, verts=6, sub=0)
        if fulani and k % 4 == 0:
            g['ball'](e, (0.022, 0.022, 0.026), g['mat']('GoldBead', '#d9a520', rough=0.25), sub=1)

def h_fulani(g, col):
    h_braids(g, col, n=16, end_z=1.55, r=0.016, fulani=True)
    braid = g['MATS']['Braid' + col]
    g['tube'](scalp_point(0, 0, 0.16), scalp_point(55, 0, 0.17), 0.018, 0.016, braid, verts=6, sub=0)   # centre braid
    for sx in (-1, 1):                                                                                   # cowries at the temples
        g['ball']((sx * 0.16, -0.06, 1.75), (0.016, 0.01, 0.022), g['mat']('Cowrie', '#f3ecd9', rough=0.3), sub=1)

def h_locs(g, col, long=False):
    loc = g['print_mat']('Loc' + col, 'kitenge', [col, mix(col, '#000000', 0.25)], scale=30)
    cap(g, col, (0.158, 0.152, 0.125), 0.075, 0.008, loc)
    n = 30 if long else 40
    for k in range(n):
        az = -150 + (k / (n - 1)) * 300
        th = 40 + (k % 3) * 18
        if abs(az) < 45 and th < 70:
            th = 30                                          # front locs start high and fall to the sides
        p = scalp_point(th, az, 0.16)
        drop = 0.55 if long else 0.16
        e = (p[0] * 1.45, p[1] * 1.2 + 0.03, p[2] - drop - 0.03 * (k % 2))
        if abs(az) < 45:
            e = (math.copysign(0.2, az if az else 1), 0.0, p[2] - drop * 0.5)
        g['tube'](p, e, 0.026, 0.022, loc, verts=7, sub=0)

def h_isiowu(g, col):
    cap(g, col, lumpy=0.003)
    thread = g['print_mat']('Thread', 'stripes', ['#0c0807', '#2a1c14'], scale=80)
    for th, az in ((0, 0), (40, 50), (40, -50), (45, 140), (45, -140), (55, 95), (55, -95)):
        p = scalp_point(th, az, 0.15)
        q = scalp_point(th + 10, az, 0.34)
        g['tube'](p, q, 0.032, 0.009, thread, verts=10)

def h_bun(g, col):
    cap(g, col, lumpy=0.002, m=hmat(g, col, sheen=0.4))
    coils(g['ball']((0, 0.07, 2.06), (0.1, 0.09, 0.08), hmat(g, col), sub=2), 0.01)

def h_bob(g, col):
    g['lathe']([(0.0, 2.0), (0.12, 1.99), (0.18, 1.93), (0.195, 1.8), (0.19, 1.69), (0.17, 1.66)], hmat(g, col, sheen=0.5), (0, 0.065, 0), sy=0.95, name='Bob')

def h_press(g, col):
    g['lathe']([(0.0, 2.0), (0.12, 1.99), (0.18, 1.93), (0.19, 1.8), (0.19, 1.6), (0.21, 1.42), (0.2, 1.38)], hmat(g, col, sheen=0.6), (0, 0.075, 0), sy=0.9, name='Press')


HAIR = {
    'waves': h_waves, 'hightop': h_hightop, 'twa': h_twa, 'afro_m': h_afro, 'afro_l': lambda g, c: h_afro(g, c, True),
    'puffs': h_puffs, 'bantu': h_bantu, 'cornrows': h_cornrows, 'braids': h_braids, 'fulani': h_fulani,
    'locs_s': h_locs, 'locs_l': lambda g, c: h_locs(g, c, True), 'isiowu': h_isiowu, 'bun': h_bun, 'bob': h_bob, 'press': h_press,
}


# ── head items ──────────────────────────────────────────────────────────────
def hd_fila(g, sk):
    m = g['mat']('Fila', '#24335a', rough=0.8, sheen=0.4)
    ob = g['ball']((0.03, 0.03, 1.98), (0.175, 0.165, 0.09), m, sub=2); ob.rotation_euler = (0, math.radians(-14), 0)
    g['lathe']([(0.162, 1.94), (0.165, 1.9), (0.0, 1.9)], m, (0, 0.02, 0), name='FilaBand')

def hd_okpu(g, sk):
    red = g['mat']('OkpuMme', '#b3121f', rough=0.85, sheen=0.5)
    g['lathe']([(0.0, 2.04), (0.15, 2.04), (0.163, 1.98), (0.166, 1.9), (0.0, 1.9)], red, (0, 0.01, 0), name='RedCap')

def hd_ichafu(g, sk):
    m = g['print_mat']('Ichafu', 'ankara', ['#1f5fb8', '#f2b632', '#1f5fb8', '#f1ece0', '#c2412b'], scale=6)
    g['ball']((0, 0.03, 1.93), (0.178, 0.172, 0.15), m, sub=2)
    g['ball']((0.05, -0.08, 2.06), (0.06, 0.04, 0.05), m, sub=2)          # the knot on top
    g['ball']((-0.05, -0.08, 2.06), (0.06, 0.04, 0.05), m, sub=2)

def hd_gele(g, sk, cols):
    import bpy
    gele = g['print_mat']('Gele' + cols[0], 'kitenge', cols, scale=10)
    for i, (z, rr, tilt) in enumerate([(1.86, 0.17, 0), (1.92, 0.168, 6), (1.98, 0.155, -5), (2.03, 0.13, 4)]):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.04, location=(0, 0.01, z), rotation=(math.radians(tilt - 8), 0, math.radians(i * 20)))
        g['link'](bpy.context.object, gele, 1)
    g['ball']((0, 0.02, 2.0), (0.15, 0.14, 0.09), gele, sub=2)
    for k in range(5):                                                       # pleats fanning up at the back
        f = g['ball'](((k - 2) * 0.06, 0.06, 2.1 + 0.02 * (2 - abs(k - 2))), (0.05, 0.025, 0.11), gele, sub=2)
        f.rotation_euler = (math.radians(-20), math.radians((k - 2) * 18), 0)

def hd_straw(g, sk):
    m = g['print_mat']('Straw', 'kitenge', ['#d8b86a', '#c39a4a', '#e2c886'], scale=40)
    g['lathe']([(0.0, 2.08), (0.13, 2.08), (0.16, 1.95), (0.3, 1.92), (0.31, 1.9), (0.0, 1.9)], m, (0, 0.02, 0), name='Straw')
    g['lathe']([(0.165, 1.99), (0.168, 1.95)], g['mat']('StrawBand', '#7a2a1c'), (0, 0.02, 0), name='Band')

def hd_feather(g, sk):
    g['lathe']([(0.158, 1.92), (0.158, 1.87)], g['mat']('Headband', '#f6f1e7', rough=0.6), (0, 0.01, 0), name='Band')
    for k, col in enumerate(('#d7261e', '#f6f1e7', '#1f8a3a')):
        f = g['ball']((-0.05 + k * 0.05, 0.08, 2.08), (0.025, 0.012, 0.12), g['mat']('Feather' + col, col, rough=0.6), sub=2)
        f.rotation_euler = (math.radians(-15), math.radians(-20 + k * 20), 0)

def hd_okpuagu(g, sk):
    """Okpu agu: striped knitted 'leopard' cap (skill african-character-design)."""
    red, black = g['mat']('OkpuAguR', '#b3121f', rough=0.9, sheen=0.4), g['mat']('OkpuAguB', '#16110f', rough=0.9, sheen=0.4)
    zs = [1.9, 1.93, 1.96, 1.99, 2.02, 2.05]
    for i in range(len(zs) - 1):
        r0 = 0.168 if zs[i] < 2.0 else 0.15
        g['lathe']([(r0, zs[i]), (r0 - 0.003, zs[i + 1])], red if i % 2 == 0 else black, (0, 0.01, 0), name='Band')
    g['lathe']([(0.0, 2.06), (0.14, 2.06), (0.148, 2.05), (0.0, 2.05)], black, (0, 0.01, 0), name='Top')

def hd_sapone(g, sk):
    """Sapone hat (Burkina Faso, Mossi): conical woven straw with leather trim, worn near Ouagadougou."""
    straw = g['print_mat']('SaponeStraw', 'kitenge', ['#d8b86a', '#b8924a', '#e6cf96'], scale=36)
    leather = g['mat']('SaponeLeather', '#7a2a1c', rough=0.55)
    g['lathe']([(0.0, 2.3), (0.04, 2.25), (0.14, 2.03), (0.2, 1.95), (0.32, 1.91), (0.33, 1.89), (0.0, 1.89)], straw, (0, 0.02, 0), name='Sapone')
    g['lathe']([(0.155, 2.02), (0.185, 1.965)], leather, (0, 0.02, 0), name='Trim')
    g['lathe']([(0.33, 1.905), (0.335, 1.885)], leather, (0, 0.02, 0), name='Rim')
    g['ball']((0, 0.02, 2.3), (0.03, 0.03, 0.03), leather, sub=1)

HEAD = {'okpu_agu': hd_okpuagu, 'sapone': hd_sapone, 'fila': hd_fila, 'okpu': hd_okpu, 'ichafu': hd_ichafu,
        'gele_gold': lambda g, sk: hd_gele(g, sk, ['#d9a520', '#f1d27a', '#b8861a']),
        'gele_purple': lambda g, sk: hd_gele(g, sk, ['#6a2a8a', '#c9a0dc', '#4a1a66']),
        'straw': hd_straw, 'feather': hd_feather}


# ── tops (both builds) ──────────────────────────────────────────────────────
def t_tee(g, sk, col):
    m = g['mat']('Tee' + col, col, rough=0.8)
    sleeves(g, sk, m, 'short'); torso(g, sk, m, hem=0.86)

def t_polo(g, sk):
    m = g['mat']('Polo', '#24335a', rough=0.75)
    sleeves(g, sk, m, 'short'); torso(g, sk, m, hem=0.86)
    for sx in (-1, 1):
        c = g['ball']((sx * 0.045, -0.085, 1.55), (0.05, 0.02, 0.03), g['mat']('PoloCollar', '#f1ece0'), sub=1); c.rotation_euler = (0, sx * math.radians(25), 0)

def t_ankara(g, sk, cols, name):
    m = g['print_mat'](name, 'ankara', cols, scale=5.5)
    sleeves(g, sk, m, 'short'); torso(g, sk, m, hem=0.84)

def t_isiagu(g, sk):
    m = g['print_mat']('Isiagu', 'ankara', ['#16110f', '#16110f', '#d9a520', '#16110f', '#b8202a'], scale=4.2)
    sleeves(g, sk, m, 'elbow'); torso(g, sk, m, hem=0.8)

def t_buba(g, sk):
    lace = g['mat']('Lace', '#f6f1e7', rough=0.7, sheen=0.6)
    sleeves(g, sk, lace, 'short'); torso(g, sk, lace, hem=0.9)
    P, R, N, female = sk
    for side, sx in (('L', -1), ('R', 1)):
        s = P[N['sh' + side]]
        g['ball']((s[0], 0, 1.46), (0.09, 0.085, 0.08), lace, sub=2)        # puff sleeves

def t_kaftan(g, sk):
    m = g['mat']('Kaftan', '#efe6d2', rough=0.8, sheen=0.3)
    sleeves(g, sk, m, 'long', 0.03); torso(g, sk, m, hem=0.45, flare=0.04)
    gold = g['mat']('Embroid', '#c9a227', rough=0.4)
    for k in range(9):                                                      # embroidered neckline
        g['ball']((0, -0.175, 1.52 - k * 0.035), (0.012, 0.006, 0.012), gold, sub=1)

def t_agbada(g, sk):
    m = g['mat']('Agbada', '#6fa8d6', rough=0.75, sheen=0.4)
    torso(g, sk, m, hem=0.3, flare=0.12, sy=0.7)
    wide_sleeves(g, sk, m)
    white = g['mat']('AgbEmb', '#f6f1e7', rough=0.5)
    for k in range(12):                                                     # embroidered chest panel
        a = math.radians(-60 + k * 11)
        g['ball']((0.12 * math.sin(a), -0.17, 1.42 - 0.1 * math.cos(a)), (0.014, 0.006, 0.014), white, sub=1)

def t_jersey(g, sk):
    m = g['print_mat']('Jersey', 'stripes', ['#1f8a4c', '#1f8a4c', '#f2efe8', '#1f8a4c'], scale=7)
    sleeves(g, sk, m, 'short'); torso(g, sk, m, hem=0.86)

def t_hoodie(g, sk):
    m = g['mat']('Hoodie', '#7b8088', rough=0.9)
    sleeves(g, sk, m, 'long', 0.026); torso(g, sk, m, hem=0.84)
    g['ball']((0, 0.14, 1.56), (0.16, 0.08, 0.09), m, sub=2)               # hood down behind the neck
    g['lathe']([(0.12, 1.1), (0.13, 0.96)], g['mat']('HoodiePocket', '#6a6f77'), (0, 0, 0), sy=1.3, name='Pocket')

def t_dashiki(g, sk):
    m = g['mat']('Dashiki', '#d7261e', rough=0.8)
    yoke = g['print_mat']('Yoke', 'kitenge', ['#f6c21c', '#16110f', '#1f8a3a', '#f6c21c'], scale=14)
    sleeves(g, sk, m, 'short', 0.03); torso(g, sk, m, hem=0.82, flare=0.03)
    g['lathe']([(0.07, 1.62), (0.17, 1.56), (0.21, 1.42), (0.0, 1.42)], yoke, (0, -0.005, 0), sy=0.78, name='Yoke')

def t_puff(g, sk):
    m = g['print_mat']('PuffAnk', 'ankara', ['#e0218a', '#f2b632', '#1f5fb8', '#f6f1e7', '#e0218a'], scale=6)
    sleeves(g, sk, m, 'short'); torso(g, sk, m, hem=0.9)
    P, R, N, female = sk
    for side, sx in (('L', -1), ('R', 1)):
        s = P[N['sh' + side]]
        g['ball']((s[0] + sx * 0.02, 0, 1.45), (0.1, 0.095, 0.09), m, sub=2)

def t_fdf_smock(g, sk):
    """Mossi cotton smock in Faso Dan Fani: strip-woven bands sewn together, wide and loose."""
    m = g['print_mat']('FDF', 'stripes', ['#1d2c5e', '#f1ece0', '#c8312b', '#1d2c5e', '#f1ece0', '#f2b632'], scale=9)
    torso(g, sk, m, hem=0.62, flare=0.08, sy=0.76)
    sleeves(g, sk, m, 'short', 0.04)

def t_koko(g, sk):
    """Koko Dunda (Bobo-Dioulasso tie-dye): soft blotchy rings."""
    m = g['print_mat']('Koko', 'ankara', ['#e07a1f', '#f6d36b', '#e07a1f', '#7a2a1c', '#f6d36b'], scale=3.2)
    sleeves(g, sk, m, 'short'); torso(g, sk, m, hem=0.84)

TOP = {
    'fdf_smock': t_fdf_smock, 'koko': t_koko,
    'jersey_bf': lambda g, sk: (lambda m: (sleeves(g, sk, m, 'short'), torso(g, sk, m, hem=0.86)))(g['print_mat']('JerseyBF', 'stripes', ['#ef2b2d', '#ef2b2d', '#fcd116', '#009e49', '#009e49'], scale=4)),
    'tee_white': lambda g, sk: t_tee(g, sk, '#f2efe8'), 'tee_red': lambda g, sk: t_tee(g, sk, '#c8312b'),
    'tee_green': lambda g, sk: t_tee(g, sk, '#1f8a4c'), 'polo': t_polo,
    'ankara_green': lambda g, sk: t_ankara(g, sk, ['#1f6b4a', '#f2b632', '#1f6b4a', '#e8e0cc', '#c2412b'], 'AnkG'),
    'ankara_blue': lambda g, sk: t_ankara(g, sk, ['#1f4fa0', '#f28c28', '#1f4fa0', '#f6f1e7', '#2bb673'], 'AnkB'),
    'isiagu': t_isiagu, 'buba': t_buba, 'kaftan': t_kaftan, 'agbada': t_agbada, 'jersey': t_jersey,
    'hoodie': t_hoodie, 'dashiki': t_dashiki, 'puff': t_puff,
}


# ── bottoms (both builds) ───────────────────────────────────────────────────
BOTTOM = {
    'fdf_wrapper': lambda g, sk: skirt(g, sk, g['print_mat']('FDFw', 'stripes', ['#c8312b', '#f1ece0', '#16110f', '#f2b632'], scale=10)),
    'trousers': lambda g, sk: legs(g, sk, g['mat']('Trousers', '#2b2f3a', rough=0.75)),
    'jeans': lambda g, sk: legs(g, sk, g['mat']('Jeans', '#2f4b7a', rough=0.85)),
    'shorts': lambda g, sk: legs(g, sk, g['mat']('Shorts', '#b59a6a', rough=0.8), 0.03, 'thigh'),
    'sokoto': lambda g, sk: legs(g, sk, g['mat']('Sokoto', '#efe6d2', rough=0.8), 0.045),
    'skirt_ankara': lambda g, sk: skirt(g, sk, g['print_mat']('SkirtAnk', 'ankara', ['#e0218a', '#f2b632', '#1f5fb8', '#f6f1e7'], scale=5.5), hem=0.48, flare=0.08),
    'george': lambda g, sk: skirt(g, sk, g['print_mat']('George', 'kitenge', ['#6e1430', '#d9a520', '#6e1430', '#f1d27a'], scale=5)),
    'akwete': lambda g, sk: skirt(g, sk, g['print_mat']('Akwete', 'blanket', ['#16110f', '#b8202a', '#d9a520', '#16110f'], scale=7)),
    'adire': lambda g, sk: skirt(g, sk, g['print_mat']('Adire', 'kitenge', ['#1d2c5e', '#e8ecf4', '#1d2c5e', '#3a5a9a'], scale=7), hem=0.3, flare=0.05),
}


# ── feet (same for both builds) ─────────────────────────────────────────────
def shoes(g, sk, m, s=(0.052, 0.1, 0.048), sole=None, beads=False):
    P, R, N, female = sk
    for side in ('L', 'R'):
        ax, ay, az = P[N['an' + side]]
        g['ball']((ax, ay - 0.045, az - 0.055), s, m, sub=2)
        if sole:
            g['ball']((ax, ay - 0.045, az - 0.09), (s[0] + 0.006, s[1] + 0.006, 0.02), sole, sub=2)
        if beads:
            for k in range(5):
                g['ball']((ax - 0.03 + k * 0.015, ay - 0.12, az - 0.03), (0.01,) * 3, g['mat']('Bead' + str(k % 2), ['#d2462f', '#f6c21c'][k % 2], rough=0.3), sub=1)

FEET = {
    'sandals': lambda g, sk: shoes(g, sk, g['mat']('Sandals', '#6a4024', rough=0.5), (0.05, 0.1, 0.03)),
    'sneakers': lambda g, sk: shoes(g, sk, g['mat']('Sneaker', '#f2efe8', rough=0.5), (0.058, 0.11, 0.052), g['mat']('Sole', '#c8312b')),
    'canvas': lambda g, sk: shoes(g, sk, g['mat']('Canvas', '#1a1a1e', rough=0.7), (0.055, 0.105, 0.048), g['mat']('SoleW', '#f2efe8')),
    'beaded': lambda g, sk: shoes(g, sk, g['mat']('Beaded', '#7a1a24', rough=0.5), (0.05, 0.1, 0.035), beads=True),
}


# ── neck, face, held ────────────────────────────────────────────────────────
def necklace(g, m, n=18, r=0.13, y0=-0.17, z0=1.56, bead=0.019, drop=0.11, shape=None):
    for k in range(n):
        t = (k / (n - 1)) * 2 - 1                                   # -1 .. 1 across the chest
        a = t * math.radians(80)
        g['ball']((r * math.sin(a) * 1.05, y0 + 0.05 * (1 - math.cos(a)), z0 - drop * math.cos(a)), shape or (bead,) * 3, m, sub=1)

def flag_beads(g, cols, name):
    n = 21
    for k in range(n):
        t = (k / (n - 1)) * 2 - 1; a = t * math.radians(80)
        g['ball']((0.13 * math.sin(a) * 1.05, -0.17 + 0.05 * (1 - math.cos(a)), 1.56 - 0.11 * math.cos(a)), (0.02,) * 3,
                  g['mat'](name + str(k % len(cols)), cols[k % len(cols)], rough=0.3), sub=1)

NECK = {
    'beads_ng': lambda g, sk: flag_beads(g, ['#008751', '#f6f6f2', '#008751'], 'BeadNG'),
    'beads_bf': lambda g, sk: flag_beads(g, ['#ef2b2d', '#fcd116', '#009e49'], 'BeadBF'),
    'coral': lambda g, sk: necklace(g, g['mat']('Coral', '#d2462f', rough=0.3)),
    'cowrie': lambda g, sk: necklace(g, g['mat']('Cowrie', '#f3ecd9', rough=0.3), n=13, shape=(0.02, 0.012, 0.028)),
    'oku': lambda g, sk: [necklace(g, g['mat']('Coral', '#d2462f', rough=0.3), n=18 + 3 * i, r=0.13 + 0.02 * i, y0=-0.17 - 0.012 * i, drop=0.11 + 0.045 * i) for i in range(3)],
    'choker': lambda g, sk: [g['ball']((0.07 * math.cos(math.radians(-90 + (k - 6) * 15)) * 1.1, -0.07 + 0.03 * math.sin(math.radians(-90 + (k - 6) * 15)) - 0.01, 1.6),
                                       (0.014,) * 3, g['mat']('Ch' + str(k % 3), ['#f6c21c', '#1f8a4c', '#d7261e'][k % 3], rough=0.3), sub=1) for k in range(13)],
}

def f_glasses(g, sk, dark=False):
    import bpy
    rim = g['mat']('Rim', '#1a1210', rough=0.3)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.034, minor_radius=0.006, location=(sx * 0.058, -0.16, 1.826), rotation=(math.radians(90), 0, 0))
        g['link'](bpy.context.object, rim, 1)
        if dark:
            g['ball']((sx * 0.058, -0.158, 1.826), (0.032, 0.004, 0.032), g['mat']('Lens', '#14181c', rough=0.05), sub=1)
    g['tube']((-0.025, -0.16, 1.83), (0.025, -0.16, 1.83), 0.005, 0.005, rim, verts=6, sub=0)

def f_uli(g, sk):
    ink = g['mat']('Uli', '#120a06', rough=0.6)
    for k in range(5):                                   # dots across the forehead
        g['ball'](((k - 2) * 0.026, -0.152 + abs(k - 2) * 0.008, 1.905), (0.02, 0.008, 0.02), ink, sub=1)
    for sx in (-1, 1):                                   # a curl of dots on each cheek
        for k in range(5):
            a = math.radians(k * 70)
            g['ball']((sx * (0.085 + 0.016 * math.cos(a)), -0.122, 1.77 + 0.016 * math.sin(a)), (0.018, 0.008, 0.018), ink, sub=1)

FACE = {'glasses': f_glasses, 'shades': lambda g, sk: f_glasses(g, sk, True), 'uli': f_uli}

def held_fan(g, sk):
    x, y, z = hand(sk)
    m = g['print_mat']('Fan', 'stripes', ['#7a2a1c', '#d9a520', '#16110f'], scale=30)
    g['tube']((x, y - 0.02, z), (x + 0.02, y - 0.04, z + 0.2), 0.012, 0.01, g['mat']('FanH', '#4a2f1c'), verts=8)
    f = g['ball']((x + 0.04, y - 0.05, z + 0.3), (0.12, 0.012, 0.11), m, sub=2); f.rotation_euler = (0, math.radians(-12), 0)

def held_book(g, sk):
    x, y, z = hand(sk)
    b = g['ball']((x - 0.02, y - 0.05, z + 0.08), (0.07, 0.025, 0.1), g['mat']('Book', '#c8312b', rough=0.6), sub=0)
    import bpy
    bpy.context.object.modifiers.clear(); b.rotation_euler = (0, math.radians(8), 0)
    md = b.modifiers.new('Bev', 'BEVEL'); md.width = 0.01

def held_ball(g, sk):
    x, y, z = hand(sk)
    m = g['print_mat']('Football', 'kitenge', ['#f2efe8', '#16110f', '#f2efe8'], scale=14)
    g['ball']((x + 0.03, y - 0.08, z - 0.02), (0.11, 0.11, 0.11), m, sub=2)

def held_stick(g, sk):
    x, y, z = hand(sk)
    m = g['mat']('Stick', '#4a2f1c', rough=0.6)
    g['tube']((x + 0.02, y - 0.08, 0.0), (x, y - 0.05, z + 0.32), 0.022, 0.018, m, verts=8)
    g['ball']((x, y - 0.05, z + 0.34), (0.035,) * 3, g['mat']('StickTop', '#d9a520', rough=0.3), sub=1)

HELD = {'fan': held_fan, 'book': held_book, 'football': held_ball, 'stick': held_stick}

# slot: (builders, per build?)
SLOTS = {'feet': (FEET, False), 'bottom': (BOTTOM, True), 'top': (TOP, True), 'neck': (NECK, False),
         'face': (FACE, False), 'head': (HEAD, False), 'held': (HELD, True)}


def wanted(slot, iid=None):
    return FILTER is None or FILTER in (slot, iid)


def main():
    import bpy
    made = {'tones': TONES, 'hairCols': HAIR_COLS, 'builds': list(BUILDS), 'items': {}}
    if wanted('body'):
        for b in BUILDS:
            for i, t in enumerate(TONES):
                scene(b, t); render(f'body/{b}_t{i + 1}')
    for hid, fn in HAIR.items():
        made['items'][hid] = {'slot': 'hair', 'perBuild': False, 'cols': list(HAIR_COLS)}
        if not wanted('hair', hid):
            continue
        for cname, col in HAIR_COLS.items():
            g, body, sk = scene('a'); before = set(bpy.data.objects); fn(g, col)
            grow_head([o for o in bpy.data.objects if o not in before]); render(f'hair/{hid}_{cname}', body)
    for slot, (table, per) in SLOTS.items():
        for iid, fn in table.items():
            made['items'][iid] = {'slot': slot, 'perBuild': per}
            if not wanted(slot, iid):
                continue
            for b in (BUILDS if per else ('a',)):
                g, body, sk = scene(b); before = set(bpy.data.objects); fn(g, sk)
                if slot in ('head', 'face'):
                    grow_head([o for o in bpy.data.objects if o not in before])
                render(f'{slot}/{iid}' + (f'_{b}' if per else ''), body)
    with open(os.path.join(OUT, 'kit.json'), 'w', encoding='utf-8') as f:
        json.dump(made, f, indent=1)
    print('done', OUT)


main()
