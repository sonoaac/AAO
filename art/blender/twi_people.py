# Twi / Asante cast (12/14, plan notes/twi-plan.md), same Sims-style rig + render as zulu_people.py.
#
#   blender -b -P art/blender/twi_people.py -- <out_dir> [talk|walker|backdrop|mama]
#
#   talk      woman (Ama) / ugo (Kwabena) / elder (Nana Owusu): stand, cheer, oops, waveA, waveB -> public/world/twi/talk
#   walker    Kwabena from above: ugo_back / ugo_side / ugo_front                              -> public/world/twi/place
#   backdrop  elder, woman, dancer_a/_b (Kofi with the atumpan talking drums)                  -> public/world/twi/backdrop
#   mama      Maame (the mother in the kitchen): stand / cheer / oops / wave                    -> public/world/twi/talk
# Clothes (art/TWI_RESEARCH.md): a kente-pattern dress + head wrap for the girl; a striped batakari smock for the boy;
# a kente cloth worn like a toga over the left shoulder + ahenema sandals + a carved staff for the elder; a white shirt
# for the drummer with the pair of atumpan drums; a wax-print kaba and slit + duku head wrap for the mother.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
_YO = open(os.path.join(HERE, 'yoruba_people.py'), encoding='utf-8').read()
exec(_YO[:_YO.index('def bisi(g):')])             # argv / OUT, render(), build(), kit(), adire(), gele()

KENTE = ['#e2b21a', '#141414', '#1d7a3a', '#e2b21a', '#c0272d', '#141414', '#1f3f8a']


def kente(g, name, cols=KENTE, scale=10):
    """kente: woven strips, bands of motifs crossing checks (the 'blanket' print in kente colours)."""
    return g['print_mat'](name, 'blanket', cols, scale=scale)


def wrap(g, x, m, h=0.1):
    """a duku head wrap: a soft knot on the head."""
    g['lathe']([(0.0, 1.9 + h), (0.15, 1.9 + h), (0.19, 1.95), (0.18, 1.86), (0.0, 1.86)], m, (x, 0.01, 0), name='Duku')
    g['ball']((x + 0.04, -0.02, 1.88 + h), (0.1, 0.08, 0.06), m, sub=2)


def ama(g):
    """Ama: girl guide (woman role). A kente-pattern dress and a matching small head wrap."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5e3622'
    r, x = 'igbo', 0.0
    cloth = kente(g, 'AmaKente')
    body(r, True, cloth, short_sleeve=True, shoe_mat=mat('AmaSandal', '#8a5a2e', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.22, 1.0), (0.0, 1.0)], cloth, (x, 0, 0), sy=0.72)
    lathe([(0.22, 1.04), (0.26, 0.8), (0.29, 0.5), (0.3, 0.42), (0.0, 0.42)], cloth, (x, 0, 0), sy=0.76, name='AmaSkirt')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#120a06', lumpy=0.12)
    wrap(g, x, mat('AmaWrap', '#1d7a3a', rough=0.7), h=0.05)


def kwabena(g):
    """Kwabena: boy guide (ugo role). A striped batakari (smock) shirt, dark shorts."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4e2c1c'
    r, x = 'igbo', 0.0
    smock = print_mat('Batakari', 'stripes', ['#f0ead8', '#1f3f8a', '#f0ead8', '#c0272d', '#f0ead8', '#1f3f8a'], scale=22)
    shorts = mat('KwabenaShorts', '#3a3a44', rough=0.8)
    body(r, False, smock, legs_mat=mat('KwabenaLegs', '#4e2c1c', rough=0.6), shoe_mat=mat('KwabenaShoes', '#2a1a12', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.2, 1.56), (0.27, 1.46), (0.28, 1.05), (0.0, 1.05)], smock, (x, 0, 0), sy=0.76)
    lathe([(0.23, 1.08), (0.23, 0.9), (0.22, 0.78), (0.0, 0.78)], shorts, (x, 0, 0), sy=0.76, name='Shorts')
    ball((x, -0.17, 0.82), (0.012, 0.01, 0.06), mat('ShortsGap', '#24242a', rough=0.9), sub=1)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')


def owusu(g):
    """Nana Owusu: the elder. A kente cloth over the left shoulder (right shoulder bare), ahenema sandals, a staff."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4a2a1a'
    r, x = 'igbo', 0.0
    skin = mat('NanaSkin', '#4a2a1a', rough=0.55)
    cloth = kente(g, 'NanaKente', ['#e2b21a', '#1d7a3a', '#141414', '#e2b21a', '#c0272d'], scale=8)
    body(r, False, skin, legs_mat=skin, shoe_mat=mat('Ahenema', '#3a2210', rough=0.45), x=x)
    lathe([(0.12, 1.55), (0.26, 1.46), (0.3, 1.2), (0.33, 0.7), (0.35, 0.1), (0.0, 0.1)], cloth, (x, 0, 0), sy=0.8, name='Toga')
    tube((x - 0.18, -0.05, 1.55), (x + 0.2, 0.0, 1.0), 0.09, 0.1, cloth, verts=10)      # the cloth across the chest to the left shoulder
    ball((x - 0.2, 0.0, 1.52), (0.14, 0.14, 0.1), cloth, sub=2)                             # the gathered folds on the shoulder
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#d8d2c8')
    gold = mat('StaffGold', '#c89a2a', rough=0.3, sheen=0.4)
    wood = mat('Staff', '#4a2e18', rough=0.45)
    tube((x + 0.4, -0.12, 0.02), (x + 0.38, -0.14, 1.5), 0.022, 0.022, wood, verts=8)
    ball((x + 0.38, -0.14, 1.56), (0.07, 0.07, 0.09), gold, sub=2)                         # the gold finial of the staff


def maame(g):
    """Maame: the mother who cooks. A wax-print kaba (top) and slit (long wrapper skirt), a duku head wrap."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#56321f'
    r, x = 'igbo', 0.0
    wax = print_mat('KabaWax', 'ankara', ['#d8641e', '#2a5a9a', '#f2d24a', '#7a2a1a'], scale=6)
    body(r, True, wax, short_sleeve=True, shoe_mat=mat('MaameShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.27, 1.06), (0.0, 1.06)], wax, (x, 0, 0), sy=0.75)
    lathe([(0.25, 1.1), (0.27, 0.7), (0.29, 0.3), (0.3, 0.04), (0.0, 0.04)], wax, (x, 0, 0), sy=0.78, name='Slit')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#120a06', lumpy=0.0)
    wrap(g, x, print_mat('MaameDuku', 'ankara', ['#2a5a9a', '#d8641e', '#f2d24a'], scale=6), h=0.14)


def kofi(g):
    """Kofi: the drummer (obinna role). A white shirt, a kente sash; the pair of atumpan talking drums on a stand."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4a2818'
    r, x = 'igbo', 0.0
    shirt = mat('KofiShirt', '#f2efe6', rough=0.75)
    body(r, False, shirt, legs_mat=mat('KofiTrousers', '#2a2a30', rough=0.8), shoe_mat=mat('KofiShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.24, 1.46), (0.24, 1.08), (0.0, 1.08)], shirt, (x, 0, 0), sy=0.75)
    tube((x - 0.2, -0.17, 1.52), (x + 0.2, -0.17, 1.1), 0.04, 0.04, kente(g, 'KofiSash', scale=14), verts=8)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')
    wood = mat('AtumpanWood', '#5a3418', rough=0.5); skin = mat('AtumpanSkin', '#d8c49a', rough=0.7)
    for i, (dx, h) in enumerate(((0.44, 0.9), (0.7, 0.84))):     # the male (taller) and female drum
        lathe([(0.0, 0.05), (0.08, 0.05), (0.11, 0.3), (0.15, h - 0.05), (0.16, h), (0.0, h)], wood, (x + dx, 0.02, 0), name=f'Atumpan{i}')
        lathe([(0.0, h + 0.01), (0.162, h + 0.01), (0.0, h + 0.01)], skin, (x + dx, 0.02, 0), name=f'AtumpanHead{i}')
        for k in range(10):
            a = k / 10 * math.tau
            tube((x + dx + 0.155 * math.cos(a), 0.02 + 0.155 * math.sin(a), h - 0.02), (x + dx + 0.1 * math.cos(a), 0.02 + 0.1 * math.sin(a), 0.35),
                 0.007, 0.007, mat('Peg', '#3a2416', rough=0.7), verts=4)


mode = argv[1] if len(argv) > 1 else 'backdrop'
if mode == 'walker':
    for name, yaw in (('ugo_back', 180), ('ugo_side', -90), ('ugo_front', 0)):
        render(build('stand', kwabena), name, yaw=yaw, elev=24)
elif mode in ('talk', 'mama', 'woman', 'ugo', 'elder'):
    who = {'talk': [('woman', ama), ('ugo', kwabena), ('elder', owusu)], 'mama': [('mama', maame)],
           'woman': [('woman', ama)], 'ugo': [('ugo', kwabena)], 'elder': [('elder', owusu)]}[mode]
    for name, fn in who:
        for pose in ('stand', 'cheer', 'oops', 'waveA', 'waveB'):
            render(build(pose, fn), name if pose == 'stand' else f'{name}_{pose}')
else:
    for name, pose, fn in [('elder', 'stand', owusu), ('woman', 'stand', ama), ('dancer_a', 'danceA', kofi), ('dancer_b', 'danceB', kofi)]:
        render(build(pose, fn), name)
print('done', OUT)
