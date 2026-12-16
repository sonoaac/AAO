# Igbo cast for the lesson backdrops (12/07), Sims-style like the region characters.
#
#   blender -b -P art/blender/igbo_people.py -- <out_dir>
#
# Renders small transparent sprites (3/4 view, ~360 px tall, WEBP q78):
#   elder.webp                    titled elder: black isiagu (lion-head motifs), red okpu mme cap, coral beads, walking stick
#   woman.webp                    lace puff-sleeve blouse, double george wrapper, gele, coral beads
#                                 (-- <out> woman  renders only woman / woman_cheer / woman_oops for the room scenes)
#   dancer_a.webp / dancer_b.webp Atilogwu dancer: striped vest, raffia skirt over shorts, ankle rattles, feather headband
#   mmanwu_a.webp / mmanwu_b.webp Mmanwu masquerade: tiers of cloth + raffia, carved white mask, no person visible
# Research notes: art/IGBO_RESEARCH.md
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else 'igbo_people_out')
os.makedirs(OUT, exist_ok=True)

SRC = open(os.path.join(HERE, 'region_characters.py'), encoding='utf-8').read()
HELPERS = SRC.split('# ── The five characters')[0]

def build(pose, fn):
    """Fresh scene with the rig helpers for one pose, then the given builder."""
    sys.argv = ['blender', '--', OUT, '100', pose]
    g = {'__name__': 'igbo_people_helpers'}
    exec(HELPERS, g)
    fn(g)
    return g

# ── Builders (g = helper namespace) ───────────────────────────────────────────
def elder(g):
    mat, print_mat, lathe, ball, tube, body, head, hair_short = (g[k] for k in ('mat', 'print_mat', 'lathe', 'ball', 'tube', 'body', 'head', 'hair_short'))
    g['SKIN']['igbo'] = '#5a3524'
    r = 'igbo'; x = 0.0
    isiagu = print_mat('Isiagu', 'ankara', ['#16110f', '#16110f', '#d9a520', '#16110f', '#b8202a'], scale=4.2)
    wrapper = print_mat('GeorgeM', 'kitenge', ['#f1e6c8', '#c9a227', '#f1e6c8', '#8a1c2b'], scale=5)
    body(r, False, isiagu, shoe_mat=mat('Sandals', '#3a2416', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.17, 1.56), (0.24, 1.48), (0.23, 1.3), (0.22, 1.05), (0.24, 0.86), (0.0, 0.86)], isiagu, (x, 0, 0), sy=0.74)
    lathe([(0.23, 0.98), (0.24, 0.6), (0.27, 0.06), (0.0, 0.06)], wrapper, (x, 0, 0), sy=0.76, name='Wrapper')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#d8d2c8')                                                  # grey hair, an elder
    ball((x, -0.04, 1.71), (0.11, 0.1, 0.07), mat('BeardGrey', '#cfc8bc', rough=0.9), sub=2)
    red = mat('OkpuMme', '#b3121f', rough=0.85, sheen=0.5)
    lathe([(0.0, 2.02), (0.15, 2.02), (0.162, 1.97), (0.165, 1.9), (0.0, 1.9)], red, (x, 0.01, 0), name='RedCap')
    coral = mat('Coral', '#d2462f', rough=0.3)
    for k in range(18):                                                             # coral bead necklace
        a = math.radians(-90 + (k - 8.5) * 11)
        ball((x + 0.13 * math.cos(a) * 1.2, -0.09 + 0.07 * math.sin(a) - 0.06, 1.5 - 0.06 * abs(math.cos(a))), (0.022,) * 3, coral, sub=1)
    tube((x + 0.33, -0.1, 0.0), (x + 0.31, -0.08, 1.2), 0.022, 0.018, mat('Stick', '#4a2f1c', rough=0.6), verts=8)   # walking stick

def woman(g):
    mat, print_mat, lathe, ball, tube, body, head, hair_short = (g[k] for k in ('mat', 'print_mat', 'lathe', 'ball', 'tube', 'body', 'head', 'hair_short'))
    g['SKIN']['igbo'] = '#6a3e28'
    r = 'igbo'; x = 0.0
    lace = mat('Lace', '#f6f1e7', rough=0.7, sheen=0.6)
    george = print_mat('George', 'kitenge', ['#6e1430', '#d9a520', '#6e1430', '#f1d27a'], scale=5)
    body(r, True, lace, short_sleeve=True, shoe_mat=mat('Sandal', '#b8864a', rough=0.5), x=x)
    for sx in (-1, 1):
        ball((x + sx * 0.2, 0, 1.47), (0.09, 0.085, 0.08), lace, sub=2)            # puff sleeves
    lathe([(0.05, 1.6), (0.13, 1.56), (0.19, 1.47), (0.2, 1.36), (0.18, 1.12), (0.21, 1.0), (0.0, 1.0)], lace, (x, 0, 0), sy=0.72)
    lathe([(0.2, 1.08), (0.23, 0.7), (0.25, 0.3), (0.27, 0.04), (0.0, 0.04)], george, (x, 0, 0), sy=0.74, name='Wrapper1')
    lathe([(0.215, 1.1), (0.245, 0.85), (0.255, 0.72)], george, (x, 0, 0), sy=0.76, name='Wrapper2')    # second, shorter wrapper
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#140c08', lumpy=0.0)
    gele = print_mat('GeleGold', 'kitenge', ['#d9a520', '#f1d27a', '#b8861a'], scale=10)
    import bpy
    for i, (z, rr, tilt) in enumerate([(1.86, 0.17, 0), (1.92, 0.168, 6), (1.98, 0.155, -5), (2.03, 0.13, 4)]):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.04, location=(x, 0.01, z), rotation=(math.radians(tilt - 8), 0, math.radians(i * 20)))
        g['link'](bpy.context.object, gele, 1)
    ball((x, 0.02, 2.0), (0.15, 0.14, 0.09), gele, sub=2)
    coral = mat('Coral', '#d2462f', rough=0.3)
    for k in range(16):
        a = math.radians(-90 + (k - 7.5) * 12)
        ball((x + 0.15 * math.cos(a), -0.1 + 0.06 * math.sin(a) - 0.05, 1.5 - 0.07 * abs(math.cos(a))), (0.02,) * 3, coral, sub=1)
    for sx in (-1, 1):
        ball((x + sx * 0.15, -0.01, 1.72), (0.016, 0.016, 0.024), coral, sub=1)

def ugo(g):
    """Ugo (Ugochukwu): young man for the first-meeting lesson. Ankara shirt (our own sun / diamond print), dark trousers."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = (g[k] for k in ('mat', 'print_mat', 'lathe', 'ball', 'tube', 'body', 'head', 'hair_short'))
    g['SKIN']['igbo'] = '#62391f'
    r = 'igbo'; x = 0.0
    shirt = print_mat('UgoAnkara', 'ankara', ['#1f6b4a', '#f2b632', '#1f6b4a', '#e8e0cc', '#c2412b'], scale=5.5)
    trousers = mat('UgoTrousers', '#2b2f3a', rough=0.7)
    body(r, False, shirt, legs_mat=trousers, shoe_mat=mat('UgoShoes', '#e9e4da', rough=0.5), short_sleeve=True, x=x)
    lathe([(0.06, 1.6), (0.17, 1.56), (0.235, 1.47), (0.22, 1.28), (0.2, 1.05), (0.21, 0.88), (0.0, 0.88)], shirt, (x, 0, 0), sy=0.74)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#120a06')
    ball((x, -0.02, 1.43), (0.06, 0.03, 0.03), mat('UgoCollar', '#e8e0cc', rough=0.6), sub=1)   # collar point

def dancer(g):
    mat, print_mat, lathe, ball, tube, body, head, hair_short = (g[k] for k in ('mat', 'print_mat', 'lathe', 'ball', 'tube', 'body', 'head', 'hair_short'))
    g['SKIN']['igbo'] = '#4e2d1e'
    r = 'igbo'; x = 0.0
    vest = print_mat('DanceVest', 'stripes', ['#d7261e', '#f6c21c', '#1f8a3a', '#d7261e', '#f6c21c', '#1f8a3a'], scale=12)
    shorts = mat('Shorts', '#d7261e', rough=0.7)
    body(r, False, vest, short_sleeve=True, legs_mat=None, shoe_mat=None, x=x, sleeves=False)
    lathe([(0.06, 1.58), (0.17, 1.54), (0.22, 1.46), (0.2, 1.25), (0.18, 1.05), (0.19, 0.95), (0.0, 0.95)], vest, (x, 0, 0), sy=0.72)
    lathe([(0.19, 1.0), (0.21, 0.86), (0.0, 0.86)], shorts, (x, 0, 0), sy=0.75)
    raffia = mat('Raffia', '#d8b86a', rough=0.9)
    for k in range(44):                                                             # raffia skirt strands
        a = k / 44 * math.tau
        tube((x + 0.2 * math.sin(a), -0.15 * math.cos(a), 0.98), (x + 0.27 * math.sin(a), -0.2 * math.cos(a), 0.66), 0.018, 0.006, raffia, verts=4, sub=0)
    P, E, R, N = g['skeleton'](x, False)
    for side in ('L', 'R'):
        ax, ay, az = P[N['an' + side]]
        for k in range(6):                                                          # ankle rattles
            a = k / 6 * math.tau
            ball((ax + 0.06 * math.cos(a), ay + 0.05 * math.sin(a), az + 0.03), (0.022,) * 3, mat('Rattle', '#7a4a22', rough=0.5), sub=1)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#120a06')
    lathe([(0.158, 1.9), (0.158, 1.86)], mat('Headband', '#f6f1e7', rough=0.6), (x, 0.01, 0), name='Band')
    for k, col in enumerate(('#d7261e', '#f6f1e7', '#1f8a3a')):                    # feathers
        f = ball((x - 0.05 + k * 0.05, 0.1, 2.06), (0.025, 0.012, 0.12), mat('Feather' + col, col, rough=0.6), sub=2)
        f.rotation_euler = (math.radians(-15), math.radians(-20 + k * 20), 0)

def mmanwu(g, lean):
    mat, print_mat, lathe, ball, tube = (g[k] for k in ('mat', 'print_mat', 'lathe', 'ball', 'tube'))
    import bpy
    x = 0.0
    tiers = [((0.0, 1.95), (0.42, 1.55), '#d7261e'), ((0.0, 1.6), (0.5, 1.18), '#f6c21c'), ((0.0, 1.22), (0.56, 0.78), '#1f5fb8'),
             ((0.0, 0.84), (0.6, 0.36), '#1f8a3a'), ((0.0, 0.42), (0.62, 0.02), '#d8b86a')]
    for (r0, z0), (r1, z1), col in tiers:
        cloth = print_mat('Cloth' + col, 'stripes', [col, col, '#f6f1e7', col], scale=9)
        lathe([(0.12, z0), (r1 * 0.7, (z0 + z1) / 2), (r1, z1), (0.0, z1)], cloth, (x, 0, 0), sy=0.9, name='Tier')
        for k in range(30):                                                         # fringe on every tier
            a = k / 30 * math.tau
            tube((x + (r1 - 0.02) * math.sin(a), -(r1 - 0.02) * 0.9 * math.cos(a), z1 + 0.04), (x + (r1 + 0.01) * math.sin(a), -(r1 + 0.01) * 0.9 * math.cos(a), z1 - 0.16),
                 0.022, 0.008, mat('Fringe', '#efe2b8', rough=0.9), verts=5, sub=0)
    face = mat('MaskWhite', '#efe9df', rough=0.5)
    ball((x, -0.02, 2.12), (0.19, 0.15, 0.24), face, sub=2)                         # carved mask
    for sx in (-1, 1):
        ball((x + sx * 0.06, -0.14, 2.16), (0.035, 0.012, 0.018), mat('MaskBlack', '#1a1210', rough=0.4), sub=1)
        tube((x + sx * 0.08, 0.0, 2.28), (x + sx * 0.14, 0.02, 2.48), 0.03, 0.008, mat('Horn', '#3a2416', rough=0.5), verts=8)
    ball((x, -0.145, 2.03), (0.05, 0.012, 0.014), mat('MaskRed', '#b3121f', rough=0.4), sub=1)
    ball((x, -0.135, 2.1), (0.016, 0.02, 0.04), face, sub=1)
    for k in range(9):                                                              # red feather crest
        a = math.radians(-60 + k * 15)
        f = ball((x + 0.18 * math.sin(a), 0.04, 2.3 + 0.1 * math.cos(a)), (0.022, 0.012, 0.09), mat('Crest', '#b3121f', rough=0.6), sub=1)
        f.rotation_euler = (0, a, 0)
    bpy.ops.object.select_all(action='DESELECT')
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    root = bpy.data.objects.new('Root', None); bpy.context.scene.collection.objects.link(root)
    for o in meshes:
        o.parent = root
    root.rotation_euler = (0, math.radians(lean), 0)

# ── Render one sprite ─────────────────────────────────────────────────────────
def render(g, name, height=2.15, yaw=-18, elev=6):
    import bpy
    from mathutils import Vector
    scene = bpy.context.scene
    def area(n, loc, e, size, col):
        d = bpy.data.lights.new(n, 'AREA'); d.energy = e; d.size = size; d.color = col
        ob = bpy.data.objects.new(n, d); scene.collection.objects.link(ob); ob.location = loc
        ob.rotation_euler = (Vector((0, 0, 1.1)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    area('Key', (-2.5, -3.5, 3.5), 520, 3, (1.0, 0.92, 0.82))      # warm afternoon sun side
    area('Fill', (3, -3, 2), 200, 4, (0.85, 0.9, 1.0))
    area('Rim', (0, 3, 3), 300, 2, (1.0, 0.9, 0.8))
    w = bpy.data.worlds.new('W'); w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.35
    scene.world = w
    cd = bpy.data.cameras.new('Cam'); cd.type = 'ORTHO'; cd.ortho_scale = height * 1.12
    cam = bpy.data.objects.new('Cam', cd); scene.collection.objects.link(cam); scene.camera = cam
    target = Vector((0, 0, height / 2 + 0.02))
    e, y = math.radians(elev), math.radians(yaw)
    cam.location = target + Vector((math.sin(y) * math.cos(e), -math.cos(y) * math.cos(e), math.sin(e))) * 8
    cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.engine = 'CYCLES'; scene.cycles.samples = 64; scene.cycles.use_denoising = True
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
        for d in prefs.devices:
            d.use = True
        scene.cycles.device = 'GPU'
    except Exception:
        pass
    scene.view_settings.view_transform = 'Standard'
    scene.render.film_transparent = True
    scene.render.resolution_x, scene.render.resolution_y = 300, 360
    scene.render.image_settings.file_format = 'WEBP'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.render.image_settings.quality = 78
    scene.render.filepath = os.path.join(OUT, name + '.webp')
    bpy.ops.render.render(write_still=True)
    print('sprite', name)

if len(argv) > 1 and argv[1] == 'walker':    # Ugo walking the crossroads (igbo_places.py road): back / side / front, seen from above like that camera
    for name, yaw in (('ugo_back', 180), ('ugo_side', -90), ('ugo_front', 0)):
        render(build('stand', ugo), name, yaw=yaw, elev=24)
    print('done', OUT); raise SystemExit
if len(argv) > 1 and argv[1] in ('woman', 'ugo', 'elder', 'talk'):   # the talking cast: stand / cheer / oops (+ two wave frames)
    who = {'woman': [('woman', woman)], 'ugo': [('ugo', ugo)], 'elder': [('elder', elder)],   # elder = Ichie Nnamdi (stage 1 lessons 6-7)
           'talk': [('woman', woman), ('ugo', ugo), ('elder', elder)]}[argv[1]]
    for name, fn in who:
        for pose in ('stand', 'cheer', 'oops', 'waveA', 'waveB'):
            render(build(pose, fn), name if pose == 'stand' else f'{name}_{pose}')
    print('done', OUT); raise SystemExit
for name, pose, fn in [('elder', 'stand', elder), ('woman', 'stand', woman),
                       ('dancer_a', 'danceA', dancer), ('dancer_b', 'danceB', dancer)]:
    render(build(pose, fn), name)
for name, lean in (('mmanwu_a', -5), ('mmanwu_b', 5)):
    render(build('stand', lambda g, l=lean: mmanwu(g, l)), name, height=2.6)
print('done', OUT)
