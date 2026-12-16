# Shona / Zimbabwe cast (12/14, plan notes/shona-plan.md), the Igbo cast rig (via yoruba_people.py's kit) + render.
#
#   blender -b -P art/blender/shona_people.py -- <out_dir> [talk|walker|backdrop|mama]
#
#   talk      woman (Rufaro) / ugo (Tinashe) / elder (Sekuru Shumba): stand, cheer, oops, waveA, waveB -> public/world/shona/talk
#   walker    Tinashe from above: ugo_back / ugo_side / ugo_front                                   -> public/world/shona/place
#   backdrop  elder, woman, dancer_a/_b (Farai with the ngoma drum)                                  -> public/world/shona/backdrop
#   mama      Amai (the mother in the kitchen): stand / cheer / oops / wave                           -> public/world/shona/talk
# Clothes (art/SHONA_RESEARCH.md): a print dress for the girl; a gold + green football shirt (the Warriors' colours) for
# the boy; a brown jacket, a brimmed hat, white hair and a walking stick (tsvimbo) for the elder; a print shirt for the
# drummer with one tall ngoma; a "zambia" wrap cloth, a blouse and a dhuku head scarf for the mother.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
_YO = open(os.path.join(HERE, 'yoruba_people.py'), encoding='utf-8').read()
exec(_YO[:_YO.index('def bisi(g):')])             # argv / OUT, render(), build(), kit(), adire(), gele()


def dhuku(g, x, m, h=0.1):
    """a dhuku head scarf: a soft wrap with a knot at the back."""
    g['lathe']([(0.0, 1.9 + h), (0.15, 1.9 + h), (0.19, 1.95), (0.18, 1.86), (0.0, 1.86)], m, (x, 0.01, 0), name='Dhuku')
    g['ball']((x, 0.16, 1.9 + h * 0.4), (0.06, 0.05, 0.05), m, sub=2)


def rufaro(g):
    """Rufaro: girl guide (woman role). A print dress in teal, orange and cream, short hair."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5a321e'
    r, x = 'igbo', 0.0
    cloth = print_mat('RufaroDress', 'ankara', ['#1f8a8a', '#e8902a', '#1f6a7a', '#7a2a4a'], scale=7)
    body(r, True, cloth, short_sleeve=True, shoe_mat=mat('RufaroSandal', '#7a2a4a', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.22, 1.0), (0.0, 1.0)], cloth, (x, 0, 0), sy=0.72)
    lathe([(0.22, 1.04), (0.26, 0.8), (0.29, 0.5), (0.3, 0.42), (0.0, 0.42)], cloth, (x, 0, 0), sy=0.76, name='RufaroSkirt')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#120a06', lumpy=0.18)


def tinashe(g):
    """Tinashe: boy guide (ugo role). A gold football shirt with a green band, green shorts."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4a2a1a'
    r, x = 'igbo', 0.0
    shirt = mat('TinasheShirt', '#f2c230', rough=0.6)
    band = mat('TinasheBand', '#1d7a3a', rough=0.6)
    shorts = mat('TinasheShorts', '#1d7a3a', rough=0.8)
    body(r, False, shirt, legs_mat=mat('TinasheLegs', '#4a2a1a', rough=0.6), shoe_mat=mat('TinasheShoes', '#f4f2ea', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.2, 1.56), (0.27, 1.46), (0.28, 1.05), (0.0, 1.05)], shirt, (x, 0, 0), sy=0.76)
    lathe([(0.272, 1.33), (0.276, 1.4), (0.0, 1.4)], band, (x, 0, 0), sy=0.77, name='ChestBand')
    lathe([(0.23, 1.08), (0.23, 0.9), (0.22, 0.78), (0.0, 0.78)], shorts, (x, 0, 0), sy=0.76, name='Shorts')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')


def shumba(g):
    """Sekuru Shumba: the elder. A brown jacket, a brimmed hat, white hair, a walking stick."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#43271a'
    r, x = 'igbo', 0.0
    jacket = mat('SekuruJacket', '#6a4a2e', rough=0.75)
    body(r, False, jacket, legs_mat=mat('SekuruTrousers', '#3a3530', rough=0.8), shoe_mat=mat('SekuruShoes', '#1a1410', rough=0.35), x=x)
    lathe([(0.05, 1.62), (0.2, 1.57), (0.28, 1.46), (0.3, 1.2), (0.3, 0.95), (0.0, 0.95)], jacket, (x, 0, 0), sy=0.78, name='Jacket')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#dedad2')
    hat = mat('SekuruHat', '#4a3a2a', rough=0.7)
    lathe([(0.0, 2.08), (0.15, 2.08), (0.17, 1.98), (0.3, 1.95), (0.3, 1.93), (0.0, 1.93)], hat, (x, 0.0, 0), name='Hat')
    lathe([(0.168, 1.99), (0.172, 2.02), (0.0, 2.02)], mat('HatBand', '#1a1410', rough=0.5), (x, 0.0, 0), name='HatBand')
    stick = mat('Tsvimbo', '#3a2414', rough=0.4)
    tube((x + 0.38, -0.12, 0.02), (x + 0.36, -0.14, 1.08), 0.022, 0.022, stick, verts=8)
    ball((x + 0.36, -0.14, 1.12), (0.05, 0.05, 0.05), stick, sub=2)                         # the knob (tsvimbo)


def amai(g):
    """Amai: the mother who cooks. A zambia wrap cloth over a skirt, a plain blouse, a dhuku head scarf."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4e2c1c'
    r, x = 'igbo', 0.0
    blouse = mat('AmaiBlouse', '#3a6aa8', rough=0.7)
    zambia = print_mat('Zambia', 'ankara', ['#c8321e', '#f2c230', '#1d5a8a', '#1a1a1a'], scale=5)
    body(r, True, blouse, short_sleeve=True, shoe_mat=mat('AmaiShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.27, 1.06), (0.0, 1.06)], blouse, (x, 0, 0), sy=0.75)
    lathe([(0.25, 1.1), (0.27, 0.7), (0.29, 0.3), (0.3, 0.04), (0.0, 0.04)], zambia, (x, 0, 0), sy=0.78, name='ZambiaWrap')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#120a06', lumpy=0.0)
    dhuku(g, x, print_mat('AmaiDhuku', 'ankara', ['#f2c230', '#c8321e', '#1d5a8a'], scale=6), h=0.14)


def farai(g):
    """Farai: the drummer (obinna role). A print shirt, dark trousers; one tall ngoma drum."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#3e2216'
    r, x = 'igbo', 0.0
    shirt = print_mat('FaraiShirt', 'ankara', ['#1d7a3a', '#f2c230', '#c8321e'], scale=8)
    body(r, False, shirt, legs_mat=mat('FaraiTrousers', '#22222a', rough=0.8), shoe_mat=mat('FaraiShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.24, 1.46), (0.24, 1.08), (0.0, 1.08)], shirt, (x, 0, 0), sy=0.75)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')
    wood = mat('NgomaWood', '#5a3416', rough=0.5); skin = mat('NgomaSkin', '#d8c49a', rough=0.7)
    dx, h = 0.5, 0.95
    lathe([(0.0, 0.0), (0.08, 0.0), (0.08, 0.3), (0.15, h - 0.05), (0.16, h), (0.0, h)], wood, (x + dx, 0.02, 0), name='Ngoma')
    lathe([(0.0, h + 0.01), (0.162, h + 0.01), (0.0, h + 0.01)], skin, (x + dx, 0.02, 0), name='NgomaHead')
    for k in range(6):                                                                       # the pegs holding the skin
        a = k * math.pi / 3
        ball((x + dx + 0.155 * math.cos(a), 0.02 + 0.155 * math.sin(a), h - 0.1), (0.018, 0.018, 0.04), wood, sub=1)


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
