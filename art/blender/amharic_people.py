# Amharic cast (12/18, plan notes/amharic-plan.md), the Igbo cast rig (via yoruba_people.py's kit) + render.
#
#   blender -b -P art/blender/amharic_people.py -- <out_dir> [talk|walker|backdrop|mama]
#
#   talk      woman (Meron) / ugo (Dawit) / elder (Gash Tesfaye): stand, cheer, oops, waveA, waveB -> public/world/amharic/talk
#   walker    Dawit from above: ugo_back / ugo_side / ugo_front                                     -> public/world/amharic/place
#   backdrop  elder, woman, dancer_a/_b (Yonas with the kebero drum)                                -> public/world/amharic/backdrop
#   mama      Emama (the mother in the kitchen): stand / cheer / oops / wave                        -> public/world/amharic/talk
# Clothes (notes/amharic-plan.md): a white habesha kemis with a green-yellow-red tibeb border + a netela shawl for the girl;
# a green football shirt with the yellow star circle + white shorts for the boy; a white gabi shawl over a shirt, a cap and a
# stick for the elder; a white shirt with a tibeb band + the kebero drum for the drummer; a long white dress + a netela over
# the head for the mother.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
_YO = open(os.path.join(HERE, 'yoruba_people.py'), encoding='utf-8').read()
exec(_YO[:_YO.index('def bisi(g):')])             # argv / OUT, render(), build(), kit(), adire(), gele()

TIBEB = ['#1f8a3a', '#f2c21e', '#d8262a', '#f2c21e', '#1f8a3a', '#2a3a8a']


def tibeb(g, name):
    return g['print_mat'](name, 'stripes', TIBEB, scale=26)


def netela(g, x, m, over_head=False):
    """the thin white shawl: round the shoulders (and over the hair for the mother)."""
    lathe = g['lathe']
    lathe([(0.1, 1.61), (0.2, 1.575), (0.25, 1.5), (0.262, 1.42), (0.0, 1.42)], m, (x, 0.02, 0), sy=0.76, name='Netela')
    if over_head:
        lathe([(0.0, 2.05), (0.12, 2.03), (0.18, 1.95), (0.19, 1.82), (0.17, 1.64), (0.0, 1.64)], m, (x, 0.1, 0), sy=0.9, name='NetelaHead')   # set back: the face stays open


def meron(g):
    """Meron: girl guide (woman role). A white habesha kemis with a tibeb border at the hem, chest and cuffs, a netela."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#7a4a2c'
    r, x = 'igbo', 0.0
    kemis = mat('Kemis', '#f4f1e8', rough=0.85)
    band = tibeb(g, 'MeronTibeb')
    body(r, True, kemis, shoe_mat=mat('MeronShoes', '#6a3a2a', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.22, 1.0), (0.0, 1.0)], kemis, (x, 0, 0), sy=0.72)
    lathe([(0.22, 1.04), (0.25, 0.7), (0.27, 0.3), (0.28, 0.06), (0.0, 0.06)], kemis, (x, 0, 0), sy=0.76, name='KemisSkirt')
    lathe([(0.283, 0.2), (0.287, 0.06), (0.0, 0.06)], band, (x, 0, 0), sy=0.77, name='HemTibeb')        # tibeb along the hem
    tube((x, -0.166, 1.44), (x, -0.205, 1.06), 0.03, 0.03, band, verts=6)                               # tibeb strip down the front
    netela(g, x, mat('MeronNetela', '#fbfaf4', rough=0.9))
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair = mat('MeronHair', '#120a06', rough=0.8)                                                     # shuruba braids + a bun at the back
    lathe([(0.0, 2.04), (0.12, 2.01), (0.168, 1.94), (0.172, 1.87), (0.0, 1.87)], hair, (x, 0.045, 0), sy=0.98, name='Hair')
    for k in range(5):
        a = math.radians(-50 + k * 25)
        tube((x + 0.17 * math.sin(a), -0.12 * math.cos(a) + 0.03, 2.0 - abs(k - 2) * 0.01), (x + 0.18 * math.sin(a), 0.16, 1.92), 0.012, 0.012, hair, verts=5)
    ball((x, 0.17, 1.9), (0.08, 0.07, 0.07), hair, sub=2)


def dawit(g):
    """Dawit: boy guide (ugo role). A green football shirt with a yellow star circle, white shorts."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#6a4026'
    r, x = 'igbo', 0.0
    shirt = mat('DawitShirt', '#1f8a3a', rough=0.6)
    body(r, False, shirt, legs_mat=mat('DawitLegs', '#6a4026', rough=0.6), shoe_mat=mat('DawitShoes', '#f4f2ea', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.2, 1.56), (0.27, 1.46), (0.28, 1.05), (0.0, 1.05)], shirt, (x, 0, 0), sy=0.76)
    lathe([(0.205, 1.58), (0.215, 1.52), (0.0, 1.52)], mat('DawitRed', '#d8262a', rough=0.6), (x, 0, 0), sy=0.76, name='Collar')
    blue = mat('DawitBlue', '#1f3a9a', rough=0.6); star = mat('DawitStar', '#f2c21e', rough=0.6)
    ball((x, -0.218, 1.33), (0.075, 0.008, 0.075), blue, sub=2)                                         # the blue disc of the flag
    for n in range(5):                                                                                # with a yellow star
        a = math.pi / 2 + n * 2 * math.pi / 5
        tube((x, -0.226, 1.33), (x + 0.055 * math.cos(a), -0.226, 1.33 + 0.055 * math.sin(a)), 0.01, 0.004, star, verts=5)
    lathe([(0.23, 1.08), (0.23, 0.9), (0.22, 0.78), (0.0, 0.78)], mat('DawitShorts', '#f2f2ec', rough=0.8), (x, 0, 0), sy=0.76, name='Shorts')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')


def tesfaye(g):
    """Gash Tesfaye: the elder. A white gabi shawl over a shirt and jodhpur trousers, a cap, grey hair, a stick."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5e3a22'
    r, x = 'igbo', 0.0
    shirt = mat('TesfayeShirt', '#ece8dc', rough=0.85)
    body(r, False, shirt, legs_mat=mat('TesfayeTrousers', '#e4dfd0', rough=0.8), shoe_mat=mat('TesfayeShoes', '#3a2a1a', rough=0.5), x=x)
    gabi = mat('Gabi', '#f6f3ea', rough=0.95)
    lathe([(0.08, 1.62), (0.26, 1.57), (0.36, 1.44), (0.37, 1.1), (0.35, 0.72), (0.0, 0.72)], gabi, (x, 0, 0), sy=0.74, name='Gabi')
    lathe([(0.355, 0.8), (0.352, 0.72), (0.0, 0.72)], tibeb(g, 'GabiTibeb'), (x, 0, 0), sy=0.745, name='GabiBorder')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#dedad2')
    ball((x, -0.07, 1.6), (0.09, 0.05, 0.06), mat('GreyBeard', '#d8d4cc', rough=0.9), sub=2)
    lathe([(0.0, 2.04), (0.15, 2.03), (0.17, 1.93), (0.0, 1.93)], mat('Cap', '#3a3a44', rough=0.7), (x, 0.0, 0), name='Cap')
    stick = mat('Dula', '#5a3a1a', rough=0.4)
    tube((x + 0.5, -0.12, 0.02), (x + 0.47, -0.14, 1.08), 0.022, 0.022, stick, verts=8)
    ball((x + 0.47, -0.14, 1.12), (0.05, 0.05, 0.05), stick, sub=2)


def emama(g):
    """Emama: the mother who cooks. A long white dress with a tibeb hem, a netela over her head."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#6e4428'
    r, x = 'igbo', 0.0
    dress = mat('EmamaDress', '#f2efe4', rough=0.85)
    body(r, True, dress, shoe_mat=mat('EmamaShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.27, 1.06), (0.0, 1.06)], dress, (x, 0, 0), sy=0.75)
    lathe([(0.25, 1.1), (0.27, 0.7), (0.29, 0.3), (0.3, 0.04), (0.0, 0.04)], dress, (x, 0, 0), sy=0.78, name='Dress')
    lathe([(0.303, 0.18), (0.306, 0.04), (0.0, 0.04)], tibeb(g, 'EmamaTibeb'), (x, 0, 0), sy=0.785, name='HemTibeb')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    netela(g, x, mat('EmamaNetela', '#fbfaf4', rough=0.9), over_head=True)


def yonas(g):
    """Yonas: the drummer (obinna role). A white shirt with a tibeb band, white trousers; the kebero drum at his side."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#62391f'
    r, x = 'igbo', 0.0
    shirt = mat('YonasShirt', '#f2efe6', rough=0.8)
    body(r, False, shirt, legs_mat=mat('YonasTrousers', '#ebe6d8', rough=0.7), shoe_mat=mat('YonasShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.24, 1.56), (0.31, 1.44), (0.32, 1.0), (0.3, 0.88), (0.0, 0.88)], shirt, (x, 0, 0), sy=0.74, name='Shirt')
    lathe([(0.305, 0.98), (0.31, 0.9), (0.0, 0.9)], tibeb(g, 'YonasTibeb'), (x, 0, 0), sy=0.745, name='ShirtTibeb')
    tube((x, -0.232, 1.55), (x, -0.245, 1.1), 0.03, 0.03, tibeb(g, 'YonasChest'), verts=6)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')
    # the kebero: a long barrel drum, one wide head and one narrow, laced with leather, lying across a strap
    body_m = mat('KeberoBody', '#8a4a22', rough=0.5); skin = mat('KeberoSkin', '#e4d2a4', rough=0.7); lace = mat('KeberoLace', '#4a2a14', rough=0.6)
    dx, cz = 0.56, 0.62
    tube((x + dx, 0.02, cz - 0.34), (x + dx, 0.02, cz + 0.3), 0.2, 0.14, body_m, verts=20)
    ball((x + dx, 0.02, cz + 0.305), (0.145, 0.145, 0.01), skin, sub=2)
    ball((x + dx, 0.02, cz - 0.345), (0.2, 0.2, 0.01), skin, sub=2)
    import bpy
    for zz, rr in ((cz + 0.27, 0.15), (cz - 0.3, 0.2)):                                             # leather rings at both heads
        bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.014, location=(x + dx, 0.02, zz))
        g['link'](bpy.context.object, lace, 1)


mode = argv[1] if len(argv) > 1 else 'backdrop'
if mode == 'walker':
    for name, yaw in (('ugo_back', 180), ('ugo_side', -90), ('ugo_front', 0)):
        render(build('stand', dawit), name, yaw=yaw, elev=24)
elif mode in ('talk', 'mama', 'woman', 'ugo', 'elder'):
    who = {'talk': [('woman', meron), ('ugo', dawit), ('elder', tesfaye)], 'mama': [('mama', emama)],
           'woman': [('woman', meron)], 'ugo': [('ugo', dawit)], 'elder': [('elder', tesfaye)]}[mode]
    for name, fn in who:
        for pose in ('stand', 'cheer', 'oops', 'waveA', 'waveB'):
            render(build(pose, fn), name if pose == 'stand' else f'{name}_{pose}')
else:
    for name, pose, fn in [('elder', 'stand', tesfaye), ('woman', 'stand', meron), ('dancer_a', 'danceA', yonas), ('dancer_b', 'danceB', yonas)]:
        render(build(pose, fn), name)
print('done', OUT)
