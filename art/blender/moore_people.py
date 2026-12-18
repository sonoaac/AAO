# Mooré cast (12/17, plan notes/moore-plan.md), the Igbo cast rig (via yoruba_people.py's kit) + render.
#
#   blender -b -P art/blender/moore_people.py -- <out_dir> [talk|walker|backdrop|mama]
#
#   talk      woman (Rasmata) / ugo (Noaga) / elder (Yaaba Kulga): stand, cheer, oops, waveA, waveB -> public/world/moore/talk
#   walker    Noaga from above: ugo_back / ugo_side / ugo_front                                     -> public/world/moore/place
#   backdrop  elder, woman, dancer_a/_b (Tibo with the bendre calabash drum)                         -> public/world/moore/backdrop
#   mama      Ma (the mother in the kitchen): stand / cheer / oops / wave                           -> public/world/moore/talk
# Clothes (notes/moore-plan.md): a long striped Faso Dan Fani wrap dress + a headscarf for the girl; a green football shirt
# with a yellow star (the Burkina flag) + white shorts for the boy; a white boubou, a red fez cap and a stick for the elder;
# a striped Faso Dan Fani smock + the bendre for the drummer; a wax-print wrap + headtie for the mother.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
_YO = open(os.path.join(HERE, 'yoruba_people.py'), encoding='utf-8').read()
exec(_YO[:_YO.index('def bisi(g):')])             # argv / OUT, render(), build(), kit(), adire(), gele()


def headtie(g, x, m, h=0.1):
    """a soft head wrap with a knot at the back."""
    g['lathe']([(0.0, 1.9 + h), (0.15, 1.9 + h), (0.19, 1.95), (0.18, 1.86), (0.0, 1.86)], m, (x, 0.01, 0), name='Headtie')
    g['ball']((x, 0.16, 1.9 + h * 0.4), (0.06, 0.05, 0.05), m, sub=2)


def star5(g, x, z, y, r_out, r_in, m):
    pts = []
    for n in range(10):
        a = math.pi / 2 + n * math.pi / 5
        rr = r_out if n % 2 == 0 else r_in
        pts.append((x + rr * math.cos(a), z + rr * math.sin(a)))
    for n in range(10):
        (x1, z1), (x2, z2) = pts[n], pts[(n + 1) % 10]
        g['tube']((x1, y, z1), (x2, y, z2), 0.012, 0.012, m, verts=6)
    g['ball']((x, y + 0.002, z), (r_in * 1.1, 0.008, r_in * 1.1), m, sub=1)


def rasmata(g):
    """Rasmata: girl guide (woman role). A long Faso Dan Fani wrap dress in woven stripes, an orange headscarf."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#6e4228'
    r, x = 'igbo', 0.0
    cloth = print_mat('DanFani', 'stripes', ['#1f6a8a', '#f2f0e6', '#d8362a', '#1f6a8a', '#f2c21e'], scale=14)
    body(r, True, cloth, shoe_mat=mat('RasmataSandal', '#6a3a2a', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.22, 1.0), (0.0, 1.0)], cloth, (x, 0, 0), sy=0.72)
    lathe([(0.22, 1.04), (0.25, 0.7), (0.27, 0.3), (0.28, 0.06), (0.0, 0.06)], cloth, (x, 0, 0), sy=0.76, name='DanFaniWrap')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    headtie(g, x, mat('RasmataScarf', '#e8762a', rough=0.7), h=0.12)


def noaga(g):
    """Noaga: boy guide (ugo role). A green football shirt with a yellow star, white shorts."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5e3820'
    r, x = 'igbo', 0.0
    shirt = mat('NoagaShirt', '#1f8a3a', rough=0.6)
    shorts = mat('NoagaShorts', '#f2f2ec', rough=0.8)
    body(r, False, shirt, legs_mat=mat('NoagaLegs', '#5e3820', rough=0.6), shoe_mat=mat('NoagaShoes', '#f4f2ea', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.2, 1.56), (0.27, 1.46), (0.28, 1.05), (0.0, 1.05)], shirt, (x, 0, 0), sy=0.76)
    band = mat('NoagaRed', '#d8262a', rough=0.6)
    lathe([(0.205, 1.58), (0.215, 1.52), (0.0, 1.52)], band, (x, 0, 0), sy=0.76, name='Collar')       # red collar (flag red)
    star5(g, x, 1.33, -0.222, 0.075, 0.03, mat('NoagaStar', '#f2c21e', rough=0.6))                   # the yellow star of the flag
    lathe([(0.23, 1.08), (0.23, 0.9), (0.22, 0.78), (0.0, 0.78)], shorts, (x, 0, 0), sy=0.76, name='Shorts')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')


def yaaba(g):
    """Yaaba Kulga: the elder. A long white boubou, a red fez cap, grey hair, a stick."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#56331c'
    r, x = 'igbo', 0.0
    robe = mat('Boubou', '#f2efe6', rough=0.85)
    body(r, False, robe, legs_mat=mat('YaabaLegs', '#56331c', rough=0.6), shoe_mat=mat('YaabaSandal', '#5a3a22', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.22, 1.56), (0.34, 1.44), (0.36, 1.1), (0.34, 0.6), (0.33, 0.12), (0.0, 0.12)], robe, (x, 0, 0), sy=0.7, name='BoubouRobe')
    trim = mat('BoubouTrim', '#c8b888', rough=0.7)
    for k in range(5):                                                                           # embroidery down the chest
        ball((x, -0.235, 1.5 - k * 0.07), (0.03, 0.008, 0.02), trim, sub=1)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#dedad2')
    ball((x, -0.07, 1.6), (0.09, 0.05, 0.06), mat('GreyBeard', '#d8d4cc', rough=0.9), sub=2)
    fez = mat('Fez', '#b8202a', rough=0.6)
    lathe([(0.0, 2.08), (0.15, 2.08), (0.17, 1.92), (0.0, 1.92)], fez, (x, 0.0, 0), name='Fez')
    stick = mat('Doaanga', '#5a3a1a', rough=0.4)
    tube((x + 0.5, -0.12, 0.02), (x + 0.47, -0.14, 1.08), 0.022, 0.022, stick, verts=8)
    ball((x + 0.47, -0.14, 1.12), (0.05, 0.05, 0.05), stick, sub=2)


def ma(g):
    """Ma: the mother who cooks. A wax-print wrap and blouse, a matching headtie."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#6a4026'
    r, x = 'igbo', 0.0
    wax = print_mat('MaWax', 'ankara', ['#2a6ad8', '#f2a81e', '#1a3a8a', '#f2e06a'], scale=6)
    body(r, True, wax, shoe_mat=mat('MaShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.27, 1.06), (0.0, 1.06)], wax, (x, 0, 0), sy=0.75)
    lathe([(0.25, 1.1), (0.27, 0.7), (0.29, 0.3), (0.3, 0.04), (0.0, 0.04)], wax, (x, 0, 0), sy=0.78, name='Pagne')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    gele(g, x, wax)


def tibo(g):
    """Tibo: the drummer (obinna role). A striped Faso Dan Fani smock over trousers; the bendre calabash drum at his side."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5a3420'
    r, x = 'igbo', 0.0
    smock = print_mat('TiboSmock', 'stripes', ['#f2f0e6', '#1a1a2a', '#f2f0e6', '#c8321e', '#f2f0e6', '#1a1a2a'], scale=16)
    body(r, False, smock, legs_mat=mat('TiboTrousers', '#e8e0cc', rough=0.7), shoe_mat=mat('TiboShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.24, 1.56), (0.33, 1.44), (0.34, 1.0), (0.32, 0.86), (0.0, 0.86)], smock, (x, 0, 0), sy=0.74, name='Smock')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')
    gourd = mat('BendreGourd', '#b8862a', rough=0.55); skin = mat('BendreSkin', '#e8d6a8', rough=0.7)
    dx, cz, rad = 0.55, 0.42, 0.34                                                              # a big round calabash, skin on top
    lathe([(0.0, cz - rad), (rad * 0.6, cz - rad * 0.85), (rad, cz - rad * 0.2), (rad * 0.98, cz + rad * 0.15),
           (rad * 0.82, cz + rad * 0.55), (0.0, cz + rad * 0.55)], gourd, (x + dx, 0.02, 0), name='Bendre')
    lathe([(0.0, cz + rad * 0.56), (rad * 0.82, cz + rad * 0.56), (0.0, cz + rad * 0.56)], skin, (x + dx, 0.02, 0), name='BendreHead')
    cord = mat('BendreCord', '#6a3a1a', rough=0.6)
    for k in range(10):                                                                          # the lacing over the gourd
        a = k * math.pi / 5
        tube((x + dx + rad * 0.8 * math.cos(a), 0.02 + rad * 0.8 * math.sin(a), cz + rad * 0.5),
             (x + dx + rad * 0.95 * math.cos(a), 0.02 + rad * 0.95 * math.sin(a), cz - rad * 0.1), 0.008, 0.008, cord, verts=5)


mode = argv[1] if len(argv) > 1 else 'backdrop'
if mode == 'walker':
    for name, yaw in (('ugo_back', 180), ('ugo_side', -90), ('ugo_front', 0)):
        render(build('stand', noaga), name, yaw=yaw, elev=24)
elif mode in ('talk', 'mama', 'woman', 'ugo', 'elder'):
    who = {'talk': [('woman', rasmata), ('ugo', noaga), ('elder', yaaba)], 'mama': [('mama', ma)],
           'woman': [('woman', rasmata)], 'ugo': [('ugo', noaga)], 'elder': [('elder', yaaba)]}[mode]
    for name, fn in who:
        for pose in ('stand', 'cheer', 'oops', 'waveA', 'waveB'):
            render(build(pose, fn), name if pose == 'stand' else f'{name}_{pose}')
else:
    for name, pose, fn in [('elder', 'stand', yaaba), ('woman', 'stand', rasmata), ('dancer_a', 'danceA', tibo), ('dancer_b', 'danceB', tibo)]:
        render(build(pose, fn), name)
print('done', OUT)
