# Yoruba cast (12/11, plan notes/yoruba-plan.md), same Sims-style rig + render as igbo_people.py.
#
#   blender -b -P art/blender/yoruba_people.py -- <out_dir> [talk|walker|backdrop|maami]
#
#   talk      woman (Bísí) / ugo (Túndé) / elder (Olóyè Àjàyí): stand, cheer, oops, waveA, waveB -> public/world/yoruba/talk
#   walker    Túndé from above: ugo_back / ugo_side / ugo_front                              -> public/world/yoruba/place
#   backdrop  elder, woman, dancer_a/_b (Kúnlé with the dùndún talking drum), egungun_a/_b     -> public/world/yoruba/backdrop
#   maami     Màámi (the mother in the kitchen): stand / cheer / oops                         -> public/world/yoruba/talk
# Clothes (art/YORUBA_RESEARCH.md): bùbá (loose top) + ṣòkòtò (trousers) + fìlà cap for men; ìró (wrapper) + bùbá + gèlè
# (head-tie) for women, àdìrẹ indigo cloth; a chief in a wide agbádá robe + abetí ajá cap (folded "dog-ear" sides) with
# a staff; Egúngún = a masquerade of many cloth panels hanging from a head-piece, the person fully hidden.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else 'yoruba_people_out')
os.makedirs(OUT, exist_ok=True)

IG = open(os.path.join(HERE, 'igbo_people.py'), encoding='utf-8').read()
SRC = open(os.path.join(HERE, 'region_characters.py'), encoding='utf-8').read()
HELPERS = SRC.split('# ── The five characters')[0]
exec(IG[IG.index('# ── Render one sprite'):IG.index("if len(argv) > 1 and argv[1] == 'walker'")])   # render()


def build(pose, fn):
    sys.argv = ['blender', '--', OUT, '100', pose]
    g = {'__name__': 'yoruba_people_helpers'}
    exec(HELPERS, g)
    fn(g)
    return g


def kit(g):
    return (g[k] for k in ('mat', 'print_mat', 'lathe', 'ball', 'tube', 'body', 'head', 'hair_short'))


def adire(g, name, base='#1d2f6b', light='#8fa6d6'):
    """àdìrẹ: indigo resist-dyed cloth (pale pattern on deep blue)."""
    return g['print_mat'](name, 'kitenge', [base, light, base, '#2c4590'], scale=7)


def gele(g, x, col_mat, big=False):
    import bpy
    rings = [(1.86, 0.17, 0), (1.93, 0.172, 7), (2.0, 0.16, -6), (2.06, 0.13, 5)] + ([(2.12, 0.1, -4)] if big else [])
    for i, (z, rr, tilt) in enumerate(rings):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr * (1.15 if big else 1), minor_radius=0.045, location=(x, 0.01, z),
                                         rotation=(math.radians(tilt - 8), 0, math.radians(i * 25)))
        g['link'](bpy.context.object, col_mat, 1)
    g['ball']((x, 0.03, 2.02 + (0.05 if big else 0)), (0.16, 0.15, 0.1), col_mat, sub=2)
    if big:                                                                          # the fan of a festive gèlè at the back
        f = g['ball']((x, 0.14, 2.08), (0.2, 0.05, 0.14), col_mat, sub=2); f.rotation_euler = (math.radians(20), 0, 0)


def bisi(g):
    """Bísí: girl guide (Adaeze's role). Indigo àdìrẹ ìró + bùbá, small matching gèlè."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#6b3f29'
    r, x = 'igbo', 0.0
    cloth = adire(g, 'BisiAdire')
    body(r, True, cloth, short_sleeve=True, shoe_mat=mat('BisiSandal', '#a8743e', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.2, 1.0), (0.0, 1.0)], cloth, (x, 0, 0), sy=0.72)   # loose bùbá
    lathe([(0.2, 1.06), (0.22, 0.7), (0.24, 0.3), (0.26, 0.04), (0.0, 0.04)], cloth, (x, 0, 0), sy=0.74, name='Iro')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#140c08', lumpy=0.0)
    gele(g, x, adire(g, 'BisiGele'))
    beads = mat('Beads', '#d9a520', rough=0.3)
    for sx in (-1, 1):
        ball((x + sx * 0.15, -0.01, 1.72), (0.016, 0.016, 0.024), beads, sub=1)


def tunde(g):
    """Túndé: boy guide (Ugo's role). Cream bùbá with an embroidered neck, brown ṣòkòtò, a soft fìlà cap leaning to one side."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5e361e'
    r, x = 'igbo', 0.0
    buba = mat('TundeBuba', '#e9dcc0', rough=0.75, sheen=0.3)
    sokoto = mat('TundeSokoto', '#5b3a24', rough=0.75)
    body(r, False, buba, legs_mat=sokoto, shoe_mat=mat('TundeShoes', '#2a1a10', rough=0.5), short_sleeve=False, x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.25, 1.46), (0.25, 1.25), (0.24, 1.0), (0.25, 0.84), (0.0, 0.84)], buba, (x, 0, 0), sy=0.75)
    ball((x, -0.11, 1.5), (0.07, 0.02, 0.09), mat('Embroidery', '#8a5a1e', rough=0.6), sub=1)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#120a06')
    fila = print_mat('Fila', 'stripes', ['#7a1f2b', '#a83242', '#7a1f2b', '#d9a520'], scale=14)
    lathe([(0.0, 2.06), (0.11, 2.05), (0.16, 1.99), (0.166, 1.9), (0.0, 1.9)], fila, (x, 0.0, 0), name='Fila')
    ball((x + 0.1, 0.0, 2.02), (0.09, 0.12, 0.05), fila, sub=2)                   # the soft crown folded to one side


def ajayi(g):
    """Olóyè Àjàyí: the chief (elder role). White agbádá (wide robe) over bùbá, blue embroidery, abetí ajá cap, beads, staff."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#563220'
    r, x = 'igbo', 0.0
    agb = mat('Agbada', '#f2eee4', rough=0.6, sheen=0.5)
    body(r, False, agb, legs_mat=agb, shoe_mat=mat('ChiefShoes', '#3a2416', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.3, 1.54), (0.5, 1.46), (0.55, 1.36), (0.5, 1.0), (0.46, 0.6), (0.44, 0.28), (0.0, 0.28)], agb, (x, 0, 0), sy=0.42, seg=8, name='AgbadaRobe')
    lathe([(0.2, 0.32), (0.22, 0.04), (0.0, 0.04)], agb, (x, 0, 0), sy=0.75, name='Sokoto')
    emb = mat('AgbEmb', '#2a4a9a', rough=0.5)
    ball((x, -0.15, 1.38), (0.12, 0.02, 0.16), emb, sub=2)                         # embroidered chest panel
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#d8d2c8')
    ball((x, -0.04, 1.71), (0.1, 0.09, 0.06), mat('ChiefBeard', '#cfc8bc', rough=0.9), sub=2)
    capm = mat('AbetiAja', '#2a4a9a', rough=0.7, sheen=0.4)
    lathe([(0.0, 2.08), (0.14, 2.06), (0.17, 1.98), (0.17, 1.9), (0.0, 1.9)], capm, (x, 0.01, 0), name='Cap')
    for sx in (-1, 1):                                                               # the two folded "dog ear" flaps
        f = ball((x + sx * 0.17, 0.0, 1.96), (0.05, 0.1, 0.09), capm, sub=2); f.rotation_euler = (0, math.radians(sx * 25), 0)
    coral = mat('ChiefCoral', '#c43c28', rough=0.3)
    for k in range(18):
        a = math.radians(-90 + (k - 8.5) * 11)
        ball((x + 0.14 * math.cos(a) * 1.2, -0.12 + 0.07 * math.sin(a) - 0.06, 1.5 - 0.07 * abs(math.cos(a))), (0.022,) * 3, coral, sub=1)
    tube((x + 0.5, -0.1, 0.0), (x + 0.48, -0.08, 1.45), 0.025, 0.02, mat('Staff', '#3a2416', rough=0.5), verts=8)
    ball((x + 0.48, -0.08, 1.5), (0.05,) * 3, mat('StaffTop', '#d9a520', rough=0.3), sub=2)


def maami(g):
    """Màámi: the mother who cooks (Nne's role). Wine-red ìró + bùbá, a big gèlè, apron cloth at the waist."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5c3522'
    r, x = 'igbo', 0.0
    cloth = print_mat('MaamiAnkara', 'ankara', ['#7a1630', '#e0a62a', '#7a1630', '#f1e0b0', '#2a6a4a'], scale=5)
    body(r, True, cloth, short_sleeve=True, shoe_mat=mat('MaamiSlip', '#3a2416', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.25, 1.06), (0.0, 1.06)], cloth, (x, 0, 0), sy=0.75)
    lathe([(0.25, 1.1), (0.27, 0.7), (0.29, 0.3), (0.3, 0.04), (0.0, 0.04)], cloth, (x, 0, 0), sy=0.76, name='Iro')
    lathe([(0.275, 1.06), (0.29, 0.8), (0.0, 0.8)], mat('Apron', '#e8dcc4', rough=0.8), (x, 0, 0), sy=0.78, name='Apron')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#140c08', lumpy=0.0)
    gele(g, x, print_mat('MaamiGele', 'kitenge', ['#7a1630', '#e0a62a', '#7a1630'], scale=9), big=True)


def kunle(g):
    """Kúnlé: the drummer (Obinna's role). Striped bùbá, ṣòkòtò, fìlà; a dùndún (hourglass talking drum) under the left arm."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    import bpy
    g['SKIN']['igbo'] = '#4e2d1e'
    r, x = 'igbo', 0.0
    top = print_mat('KunleAso', 'stripes', ['#1f5a3a', '#e9dcc0', '#1f5a3a', '#d9a520'], scale=11)
    body(r, False, top, legs_mat=mat('KunleSokoto', '#e9dcc0', rough=0.75), shoe_mat=mat('KunleShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.24, 1.46), (0.23, 1.25), (0.22, 1.0), (0.23, 0.86), (0.0, 0.86)], top, (x, 0, 0), sy=0.75)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#120a06')
    lathe([(0.0, 2.04), (0.13, 2.03), (0.165, 1.96), (0.168, 1.9), (0.0, 1.9)], mat('KunleFila', '#1f5a3a', rough=0.7), (x, 0.0, 0), name='Fila')
    wood = mat('DrumWood', '#8a5a2e', rough=0.5); skin = mat('DrumSkin', '#e6d3a8', rough=0.7); cord = mat('Cord', '#d8c8a0', rough=0.8)
    dz, dx = 1.12, x + 0.26                                                           # hourglass body, lying across the hip
    drum = lathe([(0.15, -0.26), (0.09, -0.1), (0.07, 0.0), (0.09, 0.1), (0.15, 0.26)], wood, (0, 0, 0), name='Dundun')
    drum.rotation_euler = (0, math.radians(90), math.radians(-20)); drum.location = (dx, -0.08, dz)
    for s in (-1, 1):
        cap = lathe([(0.0, 0.0), (0.152, 0.0)], skin, (0, 0, 0), name='DrumHead'); cap.rotation_euler = drum.rotation_euler
        cap.location = (dx + s * 0.26 * math.cos(math.radians(-20)), -0.08 + s * 0.26 * math.sin(math.radians(-20)), dz)
    for k in range(14):                                                              # tension cords
        a = k / 14 * math.tau
        p0 = (dx - 0.24, -0.08 + 0.13 * math.cos(a), dz + 0.13 * math.sin(a)); p1 = (dx + 0.24, -0.08 + 0.13 * math.cos(a), dz + 0.13 * math.sin(a))
        tube(p0, p1, 0.006, 0.006, cord, verts=4, sub=0)
    tube((dx + 0.25, -0.16, 1.32), (dx + 0.12, -0.2, 1.22), 0.012, 0.012, mat('Stick', '#4a2f1c', rough=0.6), verts=6)   # curved drum stick


def egungun(g, lean):
    """Egúngún: tall masquerade, layers of bright cloth panels (aṣọ) falling from a flat head-piece, mesh face net, no person seen."""
    mat, print_mat, lathe, ball, tube = (g[k] for k in ('mat', 'print_mat', 'lathe', 'ball', 'tube'))
    import bpy
    x = 0.0
    cols = ['#b3121f', '#1d2f6b', '#d9a520', '#1f6b4a', '#7a1630', '#e9dcc0', '#2c4590', '#c2412b']
    for t, (z0, z1, r) in enumerate([(2.15, 1.3, 0.42), (1.75, 0.75, 0.52), (1.25, 0.04, 0.6)]):
        n = 16
        for k in range(n):                                                           # hanging panels, each its own cloth
            a = (k + t * 0.5) / n * math.tau
            m = print_mat(f'Panel{t}{k}', 'stripes', [cols[(k + t) % 8], cols[(k + t + 3) % 8], cols[(k + t) % 8]], scale=8)
            bpy.ops.mesh.primitive_cube_add(size=1, location=(x + r * math.sin(a), -r * 0.9 * math.cos(a), (z0 + z1) / 2),
                                            rotation=(0, 0, -a), scale=(0.25, 0.025, z0 - z1))
            g['link'](bpy.context.object, m, 0)                                     # a straight hanging cloth panel
    lathe([(0.0, 2.3), (0.36, 2.26), (0.42, 2.16), (0.0, 2.14)], mat('HeadPiece', '#3a2416', rough=0.6), (x, 0, 0), name='Head')
    ball((x, -0.36, 1.95), (0.14, 0.02, 0.1), mat('FaceNet', '#1a1210', rough=0.9), sub=1)
    for k in range(10):
        a = k / 10 * math.tau
        ball((x + 0.4 * math.sin(a), -0.4 * math.cos(a), 2.18), (0.03,) * 3, mat('Cowrie', '#efe9df', rough=0.4), sub=1)
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    root = bpy.data.objects.new('Root', None); bpy.context.scene.collection.objects.link(root)
    for o in meshes:
        o.parent = root
    root.rotation_euler = (0, math.radians(lean), 0)


mode = argv[1] if len(argv) > 1 else 'backdrop'
if mode == 'walker':
    for name, yaw in (('ugo_back', 180), ('ugo_side', -90), ('ugo_front', 0)):
        render(build('stand', tunde), name, yaw=yaw, elev=24)
elif mode in ('talk', 'maami', 'woman', 'ugo', 'elder'):
    who = {'talk': [('woman', bisi), ('ugo', tunde), ('elder', ajayi)], 'maami': [('maami', maami)],
           'woman': [('woman', bisi)], 'ugo': [('ugo', tunde)], 'elder': [('elder', ajayi)]}[mode]
    for name, fn in who:
        for pose in ('stand', 'cheer', 'oops', 'waveA', 'waveB'):
            render(build(pose, fn), name if pose == 'stand' else f'{name}_{pose}')
else:
    for name, pose, fn in [('elder', 'stand', ajayi), ('woman', 'stand', bisi), ('dancer_a', 'danceA', kunle), ('dancer_b', 'danceB', kunle)]:
        render(build(pose, fn), name)
    for name, lean in (('egungun_a', -5), ('egungun_b', 5)):
        render(build('stand', lambda g, l=lean: egungun(g, l)), name, height=2.6)
print('done', OUT)
