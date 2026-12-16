# Lingala / Kinshasa cast (12/14, plan notes/lingala-plan.md), the Igbo cast rig (via yoruba_people.py's kit) + render.
#
#   blender -b -P art/blender/lingala_people.py -- <out_dir> [talk|walker|backdrop|mama]
#
#   talk      woman (Esengo) / ugo (Kiese) / elder (Koko Ndombe): stand, cheer, oops, waveA, waveB -> public/world/lingala/talk
#   walker    Kiese from above: ugo_back / ugo_side / ugo_front                                 -> public/world/lingala/place
#   backdrop  elder, woman, dancer_a/_b (Fiston with the mbonda drum)                            -> public/world/lingala/backdrop
#   mama      Mama (the mother in the kitchen): stand / cheer / oops / wave                       -> public/world/lingala/talk
# Clothes (art/LINGALA_RESEARCH.md): a liputa (wax-print) dress for the girl; a sky-blue football shirt with a red +
# yellow band (the Leopards' colours) for the boy; the abacost (collarless suit jacket) + white hair + a cane for the
# elder; a bright print shirt for the drummer with one tall mbonda; a liputa wrapper + kaba top + head tie for the mother.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
_YO = open(os.path.join(HERE, 'yoruba_people.py'), encoding='utf-8').read()
exec(_YO[:_YO.index('def bisi(g):')])             # argv / OUT, render(), build(), kit(), adire(), gele()


def tie(g, x, m, h=0.1):
    """a head tie: a soft wrap with a knot at the front."""
    g['lathe']([(0.0, 1.9 + h), (0.15, 1.9 + h), (0.19, 1.95), (0.18, 1.86), (0.0, 1.86)], m, (x, 0.01, 0), name='Tie')
    g['ball']((x, -0.15, 1.93 + h * 0.5), (0.07, 0.05, 0.05), m, sub=2)


def esengo(g):
    """Esengo: girl guide (woman role). A liputa (wax-print) dress, short hair."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4e2c1c'
    r, x = 'igbo', 0.0
    cloth = print_mat('EsengoLiputa', 'ankara', ['#1f5fae', '#f2c230', '#c8321e', '#f4efe2'], scale=7)
    body(r, True, cloth, short_sleeve=True, shoe_mat=mat('EsengoSandal', '#c8321e', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.22, 1.0), (0.0, 1.0)], cloth, (x, 0, 0), sy=0.72)
    lathe([(0.22, 1.04), (0.26, 0.8), (0.29, 0.5), (0.3, 0.42), (0.0, 0.42)], cloth, (x, 0, 0), sy=0.76, name='EsengoSkirt')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#120a06', lumpy=0.18)


def kiese(g):
    """Kiese: boy guide (ugo role). A sky-blue football shirt with a red + yellow band, dark shorts."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#3e2216'
    r, x = 'igbo', 0.0
    shirt = mat('KieseShirt', '#3aa0dc', rough=0.6)
    band = print_mat('KieseBand', 'stripes', ['#f2c230', '#c8321e', '#c8321e', '#f2c230'], scale=30)
    shorts = mat('KieseShorts', '#f4f2ea', rough=0.8)
    body(r, False, shirt, legs_mat=mat('KieseLegs', '#3e2216', rough=0.6), shoe_mat=mat('KieseShoes', '#f4f2ea', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.2, 1.56), (0.27, 1.46), (0.28, 1.05), (0.0, 1.05)], shirt, (x, 0, 0), sy=0.76)
    tube((x - 0.24, -0.2, 1.5), (x + 0.24, -0.2, 1.12), 0.035, 0.035, band, verts=8)       # the diagonal band (flag colours)
    lathe([(0.23, 1.08), (0.23, 0.9), (0.22, 0.78), (0.0, 0.78)], shorts, (x, 0, 0), sy=0.76, name='Shorts')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')


def ndombe(g):
    """Koko Ndombe: the elder. A grey abacost (collarless suit jacket) + trousers, white hair, a cane."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#3e2418'
    r, x = 'igbo', 0.0
    suit = mat('Abacost', '#6a6e72', rough=0.7)
    body(r, False, suit, legs_mat=suit, shoe_mat=mat('KokoShoes', '#1a1410', rough=0.35), x=x)
    lathe([(0.05, 1.62), (0.2, 1.57), (0.28, 1.46), (0.3, 1.2), (0.3, 0.95), (0.0, 0.95)], suit, (x, 0, 0), sy=0.78, name='Jacket')
    for k in range(4):                                                                       # the buttons down the front
        ball((x, -0.235, 1.48 - k * 0.14), (0.018, 0.01, 0.018), mat('Button', '#2a2a2a', rough=0.4), sub=1)
    tube((x - 0.12, -0.2, 1.6), (x + 0.12, -0.2, 1.6), 0.025, 0.025, mat('Collar', '#5a5e62', rough=0.7), verts=8)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#dedad2')
    cane = mat('Cane', '#3a2414', rough=0.4)
    tube((x + 0.38, -0.12, 0.02), (x + 0.36, -0.14, 1.05), 0.02, 0.02, cane, verts=8)
    tube((x + 0.36, -0.14, 1.05), (x + 0.28, -0.14, 1.1), 0.022, 0.022, cane, verts=8)        # the crook


def mama(g):
    """Mama: the mother who cooks. A liputa wrapper + kaba top in the same print, a head tie."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4a2a1a'
    r, x = 'igbo', 0.0
    wax = print_mat('MamaLiputa', 'ankara', ['#d8501e', '#1d7a4a', '#f2d24a', '#5a1a2a'], scale=6)
    body(r, True, wax, short_sleeve=True, shoe_mat=mat('MamaShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.27, 1.06), (0.0, 1.06)], wax, (x, 0, 0), sy=0.75)
    lathe([(0.25, 1.1), (0.27, 0.7), (0.29, 0.3), (0.3, 0.04), (0.0, 0.04)], wax, (x, 0, 0), sy=0.78, name='Wrapper')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#120a06', lumpy=0.0)
    tie(g, x, print_mat('MamaTie', 'ankara', ['#1d7a4a', '#d8501e', '#f2d24a'], scale=6), h=0.14)


def fiston(g):
    """Fiston: the drummer (obinna role). A bright print shirt, dark trousers; one tall mbonda drum."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#3e2216'
    r, x = 'igbo', 0.0
    shirt = print_mat('FistonShirt', 'ankara', ['#f2c230', '#1f5fae', '#c8321e'], scale=8)
    body(r, False, shirt, legs_mat=mat('FistonTrousers', '#22222a', rough=0.8), shoe_mat=mat('FistonShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.24, 1.46), (0.24, 1.08), (0.0, 1.08)], shirt, (x, 0, 0), sy=0.75)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')
    wood = mat('MbondaWood', '#6a3a1a', rough=0.5); skin = mat('MbondaSkin', '#d8c49a', rough=0.7)
    dx, h = 0.5, 0.95
    lathe([(0.0, 0.0), (0.1, 0.0), (0.09, 0.25), (0.14, h - 0.05), (0.15, h), (0.0, h)], wood, (x + dx, 0.02, 0), name='Mbonda')
    lathe([(0.0, h + 0.01), (0.152, h + 0.01), (0.0, h + 0.01)], skin, (x + dx, 0.02, 0), name='MbondaHead')
    for k in range(3):                                                                       # painted bands
        lathe([(0.12 + k * 0.006, 0.45 + k * 0.15), (0.125 + k * 0.006, 0.47 + k * 0.15)], mat('Band', '#c8321e' if k % 2 else '#f2c230', rough=0.6),
              (x + dx, 0.02, 0), name='MbondaBand')


mode = argv[1] if len(argv) > 1 else 'backdrop'
if mode == 'walker':
    for name, yaw in (('ugo_back', 180), ('ugo_side', -90), ('ugo_front', 0)):
        render(build('stand', kiese), name, yaw=yaw, elev=24)
elif mode in ('talk', 'mama', 'woman', 'ugo', 'elder'):
    who = {'talk': [('woman', esengo), ('ugo', kiese), ('elder', ndombe)], 'mama': [('mama', mama)],
           'woman': [('woman', esengo)], 'ugo': [('ugo', kiese)], 'elder': [('elder', ndombe)]}[mode]
    for name, fn in who:
        for pose in ('stand', 'cheer', 'oops', 'waveA', 'waveB'):
            render(build(pose, fn), name if pose == 'stand' else f'{name}_{pose}')
else:
    for name, pose, fn in [('elder', 'stand', ndombe), ('woman', 'stand', esengo), ('dancer_a', 'danceA', fiston), ('dancer_b', 'danceB', fiston)]:
        render(build(pose, fn), name)
print('done', OUT)
