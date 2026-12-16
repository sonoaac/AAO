# Zulu cast (12/13, plan notes/zulu-plan.md), same Sims-style rig + render as igbo_people.py / swahili_people.py.
#
#   blender -b -P art/blender/zulu_people.py -- <out_dir> [talk|walker|backdrop|mama]
#
#   talk      woman (Nomsa) / ugo (Sipho) / elder (Mkhulu Ndlovu): stand, cheer, oops, waveA, waveB -> public/world/zulu/talk
#   walker    Sipho from above: ugo_back / ugo_side / ugo_front                                 -> public/world/zulu/place
#   backdrop  elder, woman, dancer_a/_b (Themba in indlamu dance dress)                         -> public/world/zulu/backdrop
#   mama      Mama (the mother in the kitchen): stand / cheer / oops / wave                     -> public/world/zulu/talk
# Clothes (art/ZULU_RESEARCH.md): a blue isishweshwe dress + beaded collar for the girl; everyday shirt + shorts for the
# boy; jacket, flat cap and an isagila (knobkerrie) stick for the elder; amabheshu (hide apron), white cow-tail armbands
# and a fur headband for the dancer; the red isicholo hat, black pleated isidwaba and a beaded top for the married mother.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
_YO = open(os.path.join(HERE, 'yoruba_people.py'), encoding='utf-8').read()
exec(_YO[:_YO.index('def bisi(g):')])             # argv / OUT, render(), build(), kit(), adire(), gele()


def beads(g, x, z, cols, r=0.2, n=24):
    """a flat beaded collar (ubuhlalu) round the neck: rings of coloured beads."""
    for ring, rr in enumerate((r, r + 0.035)):
        for k in range(n):
            a = k / n * math.tau
            if math.sin(a) > 0.55:             # leave the back of the neck clear
                continue
            g['ball']((x + rr * math.cos(a), rr * 0.8 * math.sin(a), z - ring * 0.035), (0.018, 0.018, 0.018),
                      g['mat'](f'Bead{(k + ring) % len(cols)}', cols[(k + ring) % len(cols)], rough=0.3), sub=1)


def nomsa(g):
    """Nomsa: girl guide (woman role). A blue isishweshwe dress, a red / white / black beaded collar."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5a3422'
    r, x = 'igbo', 0.0
    shwe = print_mat('Shweshwe', 'kitenge', ['#1f3f8a', '#f2f2ee', '#1f3f8a', '#c8d4ee'], scale=14)
    body(r, True, shwe, short_sleeve=True, shoe_mat=mat('NomsaShoes', '#2a1a12', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.22, 1.0), (0.0, 1.0)], shwe, (x, 0, 0), sy=0.72)
    lathe([(0.22, 1.04), (0.27, 0.8), (0.31, 0.5), (0.32, 0.42), (0.0, 0.42)], shwe, (x, 0, 0), sy=0.76, name='ShweSkirt')
    lathe([(0.322, 0.52), (0.33, 0.42), (0.0, 0.42)], mat('ShweBand', '#f2f2ee', rough=0.8), (x, 0, 0), sy=0.77)   # white hem band
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#120a06', lumpy=0.12)
    beads(g, x, 1.58, ['#c0272d', '#f4f4f0', '#141414', '#f4f4f0'])


def sipho(g):
    """Sipho: boy guide (ugo role). A green shirt, khaki shorts, a beaded wristband."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4e2c1c'
    r, x = 'igbo', 0.0
    shirt = mat('SiphoShirt', '#2f8a4a', rough=0.75)
    shorts = mat('SiphoShorts', '#b8a070', rough=0.8)
    body(r, False, shirt, legs_mat=mat('SiphoLegs', '#4e2c1c', rough=0.6), shoe_mat=mat('SiphoShoes', '#f0f0ea', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.24, 1.46), (0.24, 1.08), (0.0, 1.08)], shirt, (x, 0, 0), sy=0.75)
    lathe([(0.23, 1.1), (0.23, 0.9), (0.22, 0.78), (0.0, 0.78)], shorts, (x, 0, 0), sy=0.76, name='Shorts')
    ball((x, -0.17, 0.82), (0.012, 0.01, 0.06), mat('ShortsGap', '#4e3c22', rough=0.9), sub=1)        # the split between the legs
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')


def ndlovu(g):
    """Mkhulu Ndlovu: the elder. A brown jacket, grey trousers, a flat cap, a white beard, the isagila stick."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4a2a1a'
    r, x = 'igbo', 0.0
    shirt = mat('MkhuluShirt', '#e8e2d2', rough=0.75)
    body(r, False, shirt, legs_mat=mat('MkhuluTrousers', '#5a5a5e', rough=0.8), shoe_mat=mat('MkhuluShoes', '#2a1a10', rough=0.4), x=x)
    jacket = mat('MkhuluJacket', '#6a4a2e', rough=0.75, sheen=0.2)
    lathe([(0.08, 1.6), (0.2, 1.57), (0.27, 1.47), (0.28, 1.2), (0.29, 0.92), (0.0, 0.92)], jacket, (x, 0, 0), sy=0.78, name='Jacket')
    ball((x, -0.222, 1.32), (0.06, 0.008, 0.26), shirt, sub=2)                        # shirt at the open front
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#d8d2c8')
    ball((x, -0.05, 1.69), (0.1, 0.09, 0.08), mat('MkhuluBeard', '#e0dbd0', rough=0.9), sub=2)
    cap = mat('FlatCap', '#4a4036', rough=0.8)
    lathe([(0.0, 2.04), (0.16, 2.02), (0.18, 1.96), (0.17, 1.92), (0.0, 1.92)], cap, (x, 0.01, 0), name='Cap')
    ball((x, -0.17, 1.93), (0.13, 0.08, 0.02), cap, sub=2)                            # the peak
    wood = mat('Isagila', '#5a3a1e', rough=0.45)
    tube((x + 0.38, -0.12, 0.02), (x + 0.36, -0.14, 1.0), 0.02, 0.02, wood, verts=8)
    ball((x + 0.36, -0.14, 1.04), (0.06, 0.06, 0.06), wood, sub=2)                     # the knob of the knobkerrie


def mama(g):
    """Mama: the married mother who cooks. The red isicholo hat, a black pleated isidwaba, a red + black beaded top."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#56321f'
    r, x = 'igbo', 0.0
    top = print_mat('MamaBeadTop', 'stripes', ['#b8222a', '#141414', '#f4f4f0', '#141414', '#b8222a'], scale=18)
    body(r, True, top, short_sleeve=True, shoe_mat=mat('MamaShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.25, 1.06), (0.0, 1.06)], top, (x, 0, 0), sy=0.75)
    skirt = print_mat('Isidwaba', 'stripes', ['#1a1410', '#2e2620', '#1a1410', '#2e2620'], scale=40)
    lathe([(0.25, 1.1), (0.3, 0.7), (0.34, 0.3), (0.35, 0.04), (0.0, 0.04)], skirt, (x, 0, 0), sy=0.78, name='Isidwaba')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#120a06', lumpy=0.0)
    hat = print_mat('Isicholo', 'stripes', ['#b8222a', '#a81c24', '#b8222a', '#c8322a'], scale=30)
    lathe([(0.0, 1.9), (0.16, 1.9), (0.22, 1.97), (0.34, 2.06), (0.37, 2.1), (0.36, 2.12), (0.0, 2.13)], hat, (x, 0.01, 0), name='Isicholo')
    lathe([(0.165, 1.95), (0.17, 1.9), (0.0, 1.9)], mat('IsicholoBand', '#141414', rough=0.6), (x, 0.01, 0))


def themba(g):
    """Themba: the dancer / drummer (obinna role). Amabheshu (hide apron), white cow-tail bands, a fur headband;
    the big isigubhu drum at his side."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4a2818'
    r, x = 'igbo', 0.0
    skin = mat('ThembaSkin', '#4a2818', rough=0.55)
    vest = print_mat('ThembaVest', 'stripes', ['#f4f4f0', '#b8222a', '#141414', '#b8222a', '#f4f4f0'], scale=16)
    body(r, False, vest, legs_mat=skin, shoe_mat=skin, x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.24, 1.46), (0.24, 1.15), (0.0, 1.15)], vest, (x, 0, 0), sy=0.75)
    hide = print_mat('Amabheshu', 'kitenge', ['#7a4a26', '#e8dcc0', '#5a3418', '#e8dcc0'], scale=9)
    lathe([(0.24, 1.18), (0.26, 0.95), (0.28, 0.66), (0.0, 0.66)], hide, (x, 0, 0), sy=0.78, name='Amabheshu')
    white = mat('CowTail', '#f4f2ea', rough=0.95)
    for dx in (-0.11, 0.11):                                                     # cow-tail bands under the knees
        lathe([(0.075, 0.5), (0.1, 0.4), (0.09, 0.3), (0.0, 0.3)], white, (x + dx, 0, 0), name='Imishokobezi')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')
    lathe([(0.0, 1.94), (0.17, 1.94), (0.19, 1.88), (0.18, 1.82), (0.0, 1.82)], mat('Umqhele', '#6a4a2a', rough=1.0), (x, 0.0, 0), name='Umqhele')
    wood = mat('IsigubhuWood', '#6a4220', rough=0.5); drumskin = mat('IsigubhuSkin', '#e8d8b0', rough=0.7)
    dx = x + 0.46
    lathe([(0.0, 0.05), (0.22, 0.05), (0.23, 0.35), (0.22, 0.62), (0.0, 0.62)], wood, (dx, -0.05, 0), name='Isigubhu')
    lathe([(0.0, 0.63), (0.225, 0.63), (0.0, 0.63)], drumskin, (dx, -0.05, 0), name='IsigubhuHead')
    for k in range(12):                                                          # lacing
        a = k / 12 * math.tau
        tube((dx + 0.22 * math.cos(a), -0.05 + 0.22 * math.sin(a), 0.6), (dx + 0.22 * math.cos(a + 0.4), -0.05 + 0.22 * math.sin(a + 0.4), 0.1),
             0.008, 0.008, mat('Lace', '#3a2416', rough=0.7), verts=4)


mode = argv[1] if len(argv) > 1 else 'backdrop'
if mode == 'walker':
    for name, yaw in (('ugo_back', 180), ('ugo_side', -90), ('ugo_front', 0)):
        render(build('stand', sipho), name, yaw=yaw, elev=24)
elif mode in ('talk', 'mama', 'woman', 'ugo', 'elder'):
    who = {'talk': [('woman', nomsa), ('ugo', sipho), ('elder', ndlovu)], 'mama': [('mama', mama)],
           'woman': [('woman', nomsa)], 'ugo': [('ugo', sipho)], 'elder': [('elder', ndlovu)]}[mode]
    for name, fn in who:
        for pose in ('stand', 'cheer', 'oops', 'waveA', 'waveB'):
            render(build(pose, fn), name if pose == 'stand' else f'{name}_{pose}')
else:
    for name, pose, fn in [('elder', 'stand', ndlovu), ('woman', 'stand', nomsa), ('dancer_a', 'danceA', themba), ('dancer_b', 'danceB', themba)]:
        render(build(pose, fn), name)
print('done', OUT)
