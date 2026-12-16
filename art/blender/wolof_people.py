# Wolof / Senegal cast (12/15, plan notes/wolof-plan.md), the Igbo cast rig (via yoruba_people.py's kit) + render.
#
#   blender -b -P art/blender/wolof_people.py -- <out_dir> [talk|walker|backdrop|mama]
#
#   talk      woman (Awa) / ugo (Moodu) / elder (Maam Ndiaye): stand, cheer, oops, waveA, waveB -> public/world/wolof/talk
#   walker    Moodu from above: ugo_back / ugo_side / ugo_front                                -> public/world/wolof/place
#   backdrop  elder, woman, dancer_a/_b (Mbaye with the sabar drum)                             -> public/world/wolof/backdrop
#   mama      Yaay (the mother in the kitchen): stand / cheer / oops / wave                    -> public/world/wolof/talk
# Clothes (art/WOLOF_RESEARCH.md): a wax-print dress for the girl; a white football shirt with a green-yellow-red band
# (the Lions' colours) for the boy; a white grand boubou (mbubb), an embroidered cap, white hair and a stick for the
# elder; a print shirt for the drummer with one tall pegged sabar; a wrap cloth (sër), a blouse and a head tie (musóor)
# for the mother.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
_YO = open(os.path.join(HERE, 'yoruba_people.py'), encoding='utf-8').read()
exec(_YO[:_YO.index('def bisi(g):')])             # argv / OUT, render(), build(), kit(), adire(), gele()


def dhuku(g, x, m, h=0.1):
    """a dhuku head scarf: a soft wrap with a knot at the back."""
    g['lathe']([(0.0, 1.9 + h), (0.15, 1.9 + h), (0.19, 1.95), (0.18, 1.86), (0.0, 1.86)], m, (x, 0.01, 0), name='Dhuku')
    g['ball']((x, 0.16, 1.9 + h * 0.4), (0.06, 0.05, 0.05), m, sub=2)


def rufaro(g):
    """Awa: girl guide (woman role). A wax-print dress in orange, yellow and blue, short hair."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5a321e'
    r, x = 'igbo', 0.0
    cloth = print_mat('AwaDress', 'ankara', ['#e8562a', '#f2c21e', '#1f6a9a', '#2a1a2a'], scale=7)
    body(r, True, cloth, short_sleeve=True, shoe_mat=mat('RufaroSandal', '#7a2a4a', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.22, 1.0), (0.0, 1.0)], cloth, (x, 0, 0), sy=0.72)
    lathe([(0.22, 1.04), (0.26, 0.8), (0.29, 0.5), (0.3, 0.42), (0.0, 0.42)], cloth, (x, 0, 0), sy=0.76, name='RufaroSkirt')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#120a06', lumpy=0.18)


def tinashe(g):
    """Moodu: boy guide (ugo role). A white football shirt with a green-yellow-red band, green shorts."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4a2a1a'
    r, x = 'igbo', 0.0
    shirt = mat('MooduShirt', '#f2f2ec', rough=0.6)
    band = mat('MooduBand', '#1f8a3a', rough=0.6)
    shorts = mat('MooduShorts', '#1f8a3a', rough=0.8)
    body(r, False, shirt, legs_mat=mat('TinasheLegs', '#4a2a1a', rough=0.6), shoe_mat=mat('TinasheShoes', '#f4f2ea', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.2, 1.56), (0.27, 1.46), (0.28, 1.05), (0.0, 1.05)], shirt, (x, 0, 0), sy=0.76)
    lathe([(0.272, 1.36), (0.276, 1.4), (0.0, 1.4)], band, (x, 0, 0), sy=0.77, name='BandG')
    lathe([(0.273, 1.32), (0.277, 1.36), (0.0, 1.36)], mat('MooduBandY', '#f2c81e', rough=0.6), (x, 0, 0), sy=0.772, name='BandY')
    lathe([(0.274, 1.28), (0.278, 1.32), (0.0, 1.32)], mat('MooduBandR', '#d0201e', rough=0.6), (x, 0, 0), sy=0.774, name='BandR')
    lathe([(0.23, 1.08), (0.23, 0.9), (0.22, 0.78), (0.0, 0.78)], shorts, (x, 0, 0), sy=0.76, name='Shorts')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')


def shumba(g):
    """Maam Ndiaye: the elder. A white grand boubou (mbubb) to the ankles, an embroidered cap, white hair, a stick."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#43271a'
    r, x = 'igbo', 0.0
    jacket = mat('Mbubb', '#d8e6f4', rough=0.8)
    body(r, False, jacket, legs_mat=mat('Tubay', '#ece8dc', rough=0.8), shoe_mat=mat('Dalli', '#e8d8a8', rough=0.5), x=x)
    lathe([(0.05, 1.62), (0.2, 1.58), (0.33, 1.5), (0.38, 1.3), (0.38, 0.6), (0.4, 0.12), (0.0, 0.12)], jacket, (x, 0, 0), sy=0.55, name='Mbubb')
    lathe([(0.0, 1.58), (0.05, 1.56), (0.07, 1.42), (0.04, 1.3), (0.0, 1.26)], mat('MbubbEmbroidery', '#3a6aa8', rough=0.7), (x, -0.165, 0), sy=0.25, name='Embroidery')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#dedad2')
    hat = mat('Mbaxana', '#f0ecdc', rough=0.7)
    lathe([(0.0, 2.06), (0.15, 2.05), (0.19, 1.99), (0.19, 1.92), (0.0, 1.92)], hat, (x, 0.0, 0), name='Cap')   # a round embroidered cap
    stick = mat('Tsvimbo', '#3a2414', rough=0.4)
    tube((x + 0.5, -0.12, 0.02), (x + 0.47, -0.14, 1.08), 0.022, 0.022, stick, verts=8)
    ball((x + 0.47, -0.14, 1.12), (0.05, 0.05, 0.05), stick, sub=2)                         # the knob (tsvimbo)


def amai(g):
    """Yaay: the mother who cooks. A wrap cloth (sër), a plain blouse, a head tie (musóor)."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4e2c1c'
    r, x = 'igbo', 0.0
    blouse = mat('AmaiBlouse', '#e8d8b0', rough=0.7)
    zambia = print_mat('Ser', 'ankara', ['#5a2a8a', '#f2a81e', '#1f8a6a', '#1a1a1a'], scale=5)
    body(r, True, blouse, short_sleeve=True, shoe_mat=mat('AmaiShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.27, 1.06), (0.0, 1.06)], blouse, (x, 0, 0), sy=0.75)
    lathe([(0.25, 1.1), (0.27, 0.7), (0.29, 0.3), (0.3, 0.04), (0.0, 0.04)], zambia, (x, 0, 0), sy=0.78, name='ZambiaWrap')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#120a06', lumpy=0.0)
    dhuku(g, x, print_mat('Musoor', 'ankara', ['#f2a81e', '#5a2a8a', '#1f8a6a'], scale=6), h=0.2)


def farai(g):
    """Mbaye: the drummer (obinna role). A print shirt, dark trousers; one tall pegged sabar drum."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#3e2216'
    r, x = 'igbo', 0.0
    shirt = print_mat('MbayeShirt', 'ankara', ['#1f8a3a', '#f2c81e', '#d0201e'], scale=8)
    body(r, False, shirt, legs_mat=mat('FaraiTrousers', '#22222a', rough=0.8), shoe_mat=mat('FaraiShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.24, 1.46), (0.24, 1.08), (0.0, 1.08)], shirt, (x, 0, 0), sy=0.75)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')
    wood = mat('SabarWood', '#6a3a1a', rough=0.5); skin = mat('SabarSkin', '#e0cca0', rough=0.7)
    dx, h = 0.5, 1.05
    lathe([(0.0, 0.0), (0.07, 0.0), (0.07, 0.35), (0.12, h - 0.05), (0.13, h), (0.0, h)], wood, (x + dx, 0.02, 0), name='Sabar')
    lathe([(0.0, h + 0.01), (0.132, h + 0.01), (0.0, h + 0.01)], skin, (x + dx, 0.02, 0), name='SabarHead')
    peg = mat('SabarPeg', '#3a2010', rough=0.5)
    for k in range(10):                                                                      # the long sabar pegs round the top
        a = k * math.pi / 5
        tube((x + dx + 0.13 * math.cos(a), 0.02 + 0.13 * math.sin(a), h - 0.32), (x + dx + 0.135 * math.cos(a), 0.02 + 0.135 * math.sin(a), h - 0.08), 0.012, 0.016, peg, verts=6)


mode = argv[1] if len(argv) > 1 else 'backdrop'
if mode == 'walker':
    for name, yaw in (('ugo_back', 180), ('ugo_side', -90), ('ugo_front', 0)):
        render(build('stand', tinashe), name, yaw=yaw, elev=24)
elif mode in ('talk', 'mama', 'woman', 'ugo', 'elder'):
    who = {'talk': [('woman', rufaro), ('ugo', tinashe), ('elder', shumba)], 'mama': [('mama', amai)],
           'woman': [('woman', rufaro)], 'ugo': [('ugo', tinashe)], 'elder': [('elder', shumba)]}[mode]
    for name, fn in who:
        for pose in ('stand', 'cheer', 'oops', 'waveA', 'waveB'):
            render(build(pose, fn), name if pose == 'stand' else f'{name}_{pose}')
else:
    for name, pose, fn in [('elder', 'stand', shumba), ('woman', 'stand', rufaro), ('dancer_a', 'danceA', farai), ('dancer_b', 'danceB', farai)]:
        render(build(pose, fn), name)
print('done', OUT)
