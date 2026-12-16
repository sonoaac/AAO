# Swahili cast (12/13, plan notes/swahili-plan.md), same Sims-style rig + render as igbo_people.py / hausa_people.py.
#
#   blender -b -P art/blender/swahili_people.py -- <out_dir> [talk|walker|backdrop|mama]
#
#   talk      woman (Zawadi) / ugo (Juma) / elder (Mzee Bakari): stand, cheer, oops, waveA, waveB -> public/world/swahili/talk
#   walker    Juma from above: ugo_back / ugo_side / ugo_front                                   -> public/world/swahili/place
#   backdrop  elder, woman, dancer_a/_b (Hamisi with the ngoma drum)                               -> public/world/swahili/backdrop
#   mama      Mama (the mother in the kitchen): stand / cheer / oops / wave                       -> public/world/swahili/talk
# Clothes (art/SWAHILI_RESEARCH.md): men in the long white kanzu with an embroidered kofia cap (an elder adds a dark koti
# jacket and a walking stick); a striped kikoi wrap for the drummer; women in a kanga pair (one wrapped, one over the head
# and shoulders) or a kitenge dress with a kanga head scarf.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
_YO = open(os.path.join(HERE, 'yoruba_people.py'), encoding='utf-8').read()
exec(_YO[:_YO.index('def bisi(g):')])             # argv / OUT, render(), build(), kit(), adire(), gele()


def kanga_over(g, x, m, z=1.8):
    """the second kanga over the head and shoulders."""
    g['lathe']([(0.0, z + 0.25), (0.15, z + 0.23), (0.2, z + 0.11), (0.2, z - 0.03), (0.25, z - 0.17), (0.33, z - 0.3),
                (0.35, z - 0.4)], m, (x, 0.02, 0), sy=0.86, open_back=(50, 310), name='KangaOver')


def kofia(g, x, base, line):
    """kofia: the stiff round embroidered cap, flat on top."""
    cap = g['print_mat']('Kofia', 'stripes', [base, line, base, line, base], scale=22)
    g['lathe']([(0.0, 2.07), (0.155, 2.07), (0.17, 2.0), (0.17, 1.9), (0.0, 1.9)], cap, (x, 0.0, 0), name='Kofia')


def kanzu(g, x, m, hem=0.12):
    g['lathe']([(0.06, 1.6), (0.18, 1.56), (0.25, 1.46), (0.25, 1.2), (0.27, 0.8), (0.3, 0.4), (0.31, hem), (0.0, hem)], m, (x, 0, 0), sy=0.75, name='Kanzu')
    g['ball']((x, -0.19, 1.5), (0.03, 0.02, 0.1), g['mat']('KanzuTassel', '#c8a878', rough=0.6), sub=1)   # the tassel (kikwasi)


def zawadi(g):
    """Zawadi: girl guide (woman role). A red + yellow kanga pair with a black border."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#6e4430'
    r, x = 'igbo', 0.0
    kanga = print_mat('ZawadiKanga', 'kitenge', ['#c0272d', '#f2c230', '#c0272d', '#1a1210'], scale=6)
    body(r, True, kanga, short_sleeve=True, shoe_mat=mat('ZawadiSandal', '#7a4a26', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.2, 1.0), (0.0, 1.0)], kanga, (x, 0, 0), sy=0.72)
    lathe([(0.2, 1.06), (0.22, 0.7), (0.24, 0.3), (0.26, 0.04), (0.0, 0.04)], kanga, (x, 0, 0), sy=0.74, name='KangaWrap')
    lathe([(0.262, 0.16), (0.27, 0.04), (0.0, 0.04)], mat('KangaBorder', '#1a1210', rough=0.8), (x, 0, 0), sy=0.75)   # dark border at the hem
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#140c08', lumpy=0.0)
    kanga_over(g, x, print_mat('ZawadiKanga2', 'kitenge', ['#f2c230', '#c0272d', '#f2c230', '#1a1210'], scale=6))


def juma(g):
    """Juma: boy guide (ugo role). A white kanzu to the ankles, a kofia with green embroidery."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5e3824'
    r, x = 'igbo', 0.0
    white = mat('JumaKanzu', '#f4f2ea', rough=0.7, sheen=0.3)
    body(r, False, white, legs_mat=white, shoe_mat=mat('JumaSandals', '#3a2416', rough=0.5), x=x)
    kanzu(g, x, white)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#120a06')
    kofia(g, x, '#f4f2ea', '#2f7a4a')


def bakari(g):
    """Mzee Bakari: the elder. White kanzu, a dark grey koti jacket, a kofia with gold embroidery, a grey beard, a walking stick."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#53321f'
    r, x = 'igbo', 0.0
    white = mat('BakariKanzu', '#f2efe4', rough=0.7, sheen=0.3)
    body(r, False, white, legs_mat=white, shoe_mat=mat('BakariSandals', '#4a2a18', rough=0.5), x=x)
    kanzu(g, x, white)
    koti = mat('Koti', '#3a3e44', rough=0.7, sheen=0.2)
    lathe([(0.08, 1.6), (0.2, 1.57), (0.27, 1.47), (0.28, 1.2), (0.29, 0.95), (0.0, 0.95)], koti, (x, 0, 0), sy=0.78, name='Koti')
    ball((x, -0.222, 1.3), (0.07, 0.008, 0.3), white, sub=2)                         # the kanzu showing at the open front
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#d8d2c8')
    ball((x, -0.05, 1.69), (0.1, 0.09, 0.08), mat('MzeeBeard', '#d6d0c4', rough=0.9), sub=2)
    kofia(g, x, '#f2efe4', '#c8952a')
    tube((x + 0.38, -0.12, 0.02), (x + 0.36, -0.14, 1.05), 0.022, 0.02, mat('Fimbo', '#5a3a1e', rough=0.45), verts=8)   # fimbo (stick)


def mama(g):
    """Mama: the mother who cooks. A green + orange kitenge dress, a kanga head scarf tied up."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#62402a'
    r, x = 'igbo', 0.0
    cloth = print_mat('MamaKitenge', 'kitenge', ['#1f7a4a', '#e8862a', '#1f7a4a', '#f4e6c0'], scale=5)
    body(r, True, cloth, short_sleeve=True, shoe_mat=mat('MamaSlip', '#3a2416', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.25, 1.06), (0.0, 1.06)], cloth, (x, 0, 0), sy=0.75)
    lathe([(0.25, 1.1), (0.27, 0.7), (0.29, 0.3), (0.3, 0.04), (0.0, 0.04)], cloth, (x, 0, 0), sy=0.76, name='Kitenge')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#140c08', lumpy=0.0)
    gele(g, x, print_mat('MamaScarf', 'kitenge', ['#7a1c4a', '#f2c230', '#7a1c4a', '#1a1210'], scale=8))


def hamisi(g):
    """Hamisi: the drummer (obinna role). A blue + white striped kikoi to the knees, a white shirt; an ngoma drum at his side."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4e2d1e'
    r, x = 'igbo', 0.0
    shirt = mat('HamisiShirt', '#efe9dc', rough=0.75)
    body(r, False, shirt, legs_mat=g['SKIN'][r] if False else mat('HamisiLegs', '#4e2d1e', rough=0.6),
         shoe_mat=mat('HamisiShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.24, 1.46), (0.24, 1.15), (0.0, 1.15)], shirt, (x, 0, 0), sy=0.75)
    kikoi = print_mat('Kikoi', 'stripes', ['#1d4a8a', '#f2efe4', '#e8862a', '#f2efe4', '#1d4a8a'], scale=14)
    lathe([(0.24, 1.18), (0.25, 0.9), (0.27, 0.58), (0.0, 0.58)], kikoi, (x, 0, 0), sy=0.76, name='KikoiWrap')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#120a06')
    kofia(g, x, '#f2efe4', '#1d4a8a')
    wood = mat('NgomaWood', '#7a4a26', rough=0.5); skin = mat('NgomaSkin', '#e6d3a8', rough=0.7); peg = mat('Peg', '#3a2416', rough=0.6)
    dx = x + 0.42
    lathe([(0.0, 0.05), (0.12, 0.05), (0.15, 0.4), (0.19, 0.85), (0.0, 0.85)], wood, (dx, -0.05, 0), name='Ngoma')
    lathe([(0.0, 0.86), (0.195, 0.86), (0.0, 0.86)], skin, (dx, -0.05, 0), name='NgomaHead')
    for k in range(10):
        a = k / 10 * math.tau
        ball((dx + 0.19 * math.cos(a), -0.05 + 0.19 * math.sin(a), 0.8), (0.02, 0.02, 0.04), peg, sub=1)


mode = argv[1] if len(argv) > 1 else 'backdrop'
if mode == 'walker':
    for name, yaw in (('ugo_back', 180), ('ugo_side', -90), ('ugo_front', 0)):
        render(build('stand', juma), name, yaw=yaw, elev=24)
elif mode in ('talk', 'mama', 'woman', 'ugo', 'elder'):
    who = {'talk': [('woman', zawadi), ('ugo', juma), ('elder', bakari)], 'mama': [('mama', mama)],
           'woman': [('woman', zawadi)], 'ugo': [('ugo', juma)], 'elder': [('elder', bakari)]}[mode]
    for name, fn in who:
        for pose in ('stand', 'cheer', 'oops', 'waveA', 'waveB'):
            render(build(pose, fn), name if pose == 'stand' else f'{name}_{pose}')
else:
    for name, pose, fn in [('elder', 'stand', bakari), ('woman', 'stand', zawadi), ('dancer_a', 'danceA', hamisi), ('dancer_b', 'danceB', hamisi)]:
        render(build(pose, fn), name)
print('done', OUT)
