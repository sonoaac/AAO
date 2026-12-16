# Somali cast (12/16, plan notes/somali-plan.md), the Igbo cast rig (via yoruba_people.py's kit) + render.
#
#   blender -b -P art/blender/somali_people.py -- <out_dir> [talk|walker|backdrop|mama]
#
#   talk      woman (Hodan) / ugo (Cabdi) / elder (Awoowe Nuur): stand, cheer, oops, waveA, waveB -> public/world/somali/talk
#   walker    Cabdi from above: ugo_back / ugo_side / ugo_front                                   -> public/world/somali/place
#   backdrop  elder, woman, dancer_a/_b (Xasan with the durbaan drum)                              -> public/world/somali/backdrop
#   mama      Hooyo (the mother in the kitchen): stand / cheer / oops / wave                      -> public/world/somali/talk
# Clothes (art/SOMALI_RESEARCH.md): a long bright dress + a garbasaar headscarf for the girl; a light-blue football shirt
# with a white star (the flag) for the boy; a checked macawis, a white shirt, a white koofiyad cap, a henna-red beard and a
# stick for the elder; a striped shirt + macawis for the drummer with a durbaan; a guntiino wrap + garbasaar for the mother.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
_YO = open(os.path.join(HERE, 'yoruba_people.py'), encoding='utf-8').read()
exec(_YO[:_YO.index('def bisi(g):')])             # argv / OUT, render(), build(), kit(), adire(), gele()


def dhuku(g, x, m, h=0.1):
    """a soft head wrap with a knot at the back."""
    g['lathe']([(0.0, 1.9 + h), (0.15, 1.9 + h), (0.19, 1.95), (0.18, 1.86), (0.0, 1.86)], m, (x, 0.01, 0), name='Dhuku')
    g['ball']((x, 0.16, 1.9 + h * 0.4), (0.06, 0.05, 0.05), m, sub=2)


def garbasaar(g, x, m):
    """a garbasaar headscarf: over the head, round the back of the head and neck, falling over the shoulders."""
    dhuku(g, x, m, h=0.12)
    g['ball']((x, 0.07, 1.78), (0.215, 0.15, 0.24), m, sub=3)                                    # behind the head + neck
    g['lathe']([(0.12, 1.66), (0.2, 1.62), (0.27, 1.54), (0.29, 1.44), (0.0, 1.44)], m, (x, 0.0, 0), sy=0.78, name='Garbasaar')


def macawis(g, x, m):
    """a checked macawis (men's sarong) from the waist to the ankles."""
    g['lathe']([(0.24, 1.08), (0.25, 0.7), (0.26, 0.3), (0.26, 0.06), (0.0, 0.06)], m, (x, 0, 0), sy=0.78, name='Macawis')


def rufaro(g):
    """Hodan: girl guide (woman role). A long bright dress (dirac style) in orange and gold, a teal garbasaar."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#7a4a2e'
    r, x = 'igbo', 0.0
    cloth = print_mat('HodanDress', 'ankara', ['#e8762a', '#f2c21e', '#e8562a', '#c84a1a'], scale=9)
    body(r, True, cloth, shoe_mat=mat('HodanSandal', '#6a3a2a', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.22, 1.0), (0.0, 1.0)], cloth, (x, 0, 0), sy=0.72)
    lathe([(0.22, 1.04), (0.26, 0.7), (0.29, 0.3), (0.3, 0.06), (0.0, 0.06)], cloth, (x, 0, 0), sy=0.76, name='HodanSkirt')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    garbasaar(g, x, mat('HodanScarf', '#1f8a8a', rough=0.7))


def tinashe(g):
    """Cabdi: boy guide (ugo role). A light-blue football shirt with a white star, white shorts."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#6a3e24'
    r, x = 'igbo', 0.0
    shirt = mat('CabdiShirt', '#4a9ad8', rough=0.6)
    shorts = mat('CabdiShorts', '#f2f2ec', rough=0.8)
    body(r, False, shirt, legs_mat=mat('CabdiLegs', '#6a3e24', rough=0.6), shoe_mat=mat('CabdiShoes', '#f4f2ea', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.2, 1.56), (0.27, 1.46), (0.28, 1.05), (0.0, 1.05)], shirt, (x, 0, 0), sy=0.76)
    star = mat('CabdiStar', '#ffffff', rough=0.6)
    pts = []
    for n in range(10):
        a = math.pi / 2 + n * math.pi / 5
        rr = 0.075 if n % 2 == 0 else 0.03
        pts.append((x + rr * math.cos(a), 1.33 + rr * math.sin(a)))
    for n in range(10):                                                                      # the white star on the chest
        (x1, z1), (x2, z2) = pts[n], pts[(n + 1) % 10]
        tube((x1, -0.222, z1), (x2, -0.222, z2), 0.012, 0.012, star, verts=6)
    ball((x, -0.22, 1.33), (0.035, 0.008, 0.035), star, sub=1)
    lathe([(0.23, 1.08), (0.23, 0.9), (0.22, 0.78), (0.0, 0.78)], shorts, (x, 0, 0), sy=0.76, name='Shorts')
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')


def shumba(g):
    """Awoowe Nuur: the elder. A white shirt, a checked macawis, a white koofiyad cap, a henna-red beard, a stick."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5e3820'
    r, x = 'igbo', 0.0
    shirt = mat('NuurShirt', '#f2efe6', rough=0.8)
    body(r, False, shirt, legs_mat=mat('NuurLegs', '#5e3820', rough=0.6), shoe_mat=mat('NuurSandal', '#5a3a22', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.2, 1.56), (0.27, 1.46), (0.28, 1.05), (0.0, 1.05)], shirt, (x, 0, 0), sy=0.76)
    macawis(g, x, print_mat('NuurMacawis', 'ankara', ['#3a4a6a', '#8a7a5a', '#2a2a3a'], scale=10))
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#dedad2')
    ball((x, -0.07, 1.6), (0.1, 0.06, 0.07), mat('HennaBeard', '#8a3a22', rough=0.9), sub=2)   # the henna-red beard under the chin
    hat = mat('Koofiyad', '#f4f2ea', rough=0.7)
    lathe([(0.0, 2.06), (0.15, 2.05), (0.19, 1.99), (0.19, 1.92), (0.0, 1.92)], hat, (x, 0.0, 0), name='Cap')
    stick = mat('Ul', '#5a3a1a', rough=0.4)
    tube((x + 0.5, -0.12, 0.02), (x + 0.47, -0.14, 1.08), 0.022, 0.022, stick, verts=8)
    ball((x + 0.47, -0.14, 1.12), (0.05, 0.05, 0.05), stick, sub=2)


def amai(g):
    """Hooyo: the mother who cooks. A guntiino wrap in red and gold, a plain blouse, a dark-red garbasaar."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#6e4228'
    r, x = 'igbo', 0.0
    blouse = mat('HooyoBlouse', '#e8d8b0', rough=0.7)
    gunt = print_mat('Guntiino', 'ankara', ['#c8282a', '#f2a81e', '#8a1a2a', '#f2d06a'], scale=6)
    body(r, True, blouse, shoe_mat=mat('HooyoShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.27, 1.06), (0.0, 1.06)], gunt, (x, 0, 0), sy=0.75)
    lathe([(0.25, 1.1), (0.27, 0.7), (0.29, 0.3), (0.3, 0.04), (0.0, 0.04)], gunt, (x, 0, 0), sy=0.78, name='GuntiinoWrap')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    garbasaar(g, x, mat('HooyoScarf', '#6a1a2a', rough=0.7))


def farai(g):
    """Xasan: the drummer (obinna role). A striped shirt, a macawis; a durbaan drum at his side."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5a3420'
    r, x = 'igbo', 0.0
    shirt = print_mat('XasanShirt', 'ankara', ['#4a9ad8', '#f2f2ec', '#2a5a9a'], scale=8)
    body(r, False, shirt, legs_mat=mat('XasanLegs', '#5a3420', rough=0.6), shoe_mat=mat('XasanShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.24, 1.46), (0.24, 1.08), (0.0, 1.08)], shirt, (x, 0, 0), sy=0.75)
    macawis(g, x, print_mat('XasanMacawis', 'ankara', ['#2a3a5a', '#6a6a7a', '#1a1a2a'], scale=10))
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#0e0806')
    wood = mat('DurbaanWood', '#7a4a22', rough=0.5); skin = mat('DurbaanSkin', '#e0cca0', rough=0.7)
    dx, h = 0.5, 0.75
    lathe([(0.0, 0.0), (0.1, 0.0), (0.15, 0.3), (0.17, h - 0.05), (0.17, h), (0.0, h)], wood, (x + dx, 0.02, 0), name='Durbaan')
    lathe([(0.0, h + 0.01), (0.172, h + 0.01), (0.0, h + 0.01)], skin, (x + dx, 0.02, 0), name='DurbaanHead')
    cord = mat('DurbaanCord', '#e8d8a8', rough=0.6)
    for k in range(8):                                                                       # the lacing down the side
        a = k * math.pi / 4
        tube((x + dx + 0.17 * math.cos(a), 0.02 + 0.17 * math.sin(a), h - 0.02), (x + dx + 0.12 * math.cos(a + 0.4), 0.02 + 0.12 * math.sin(a + 0.4), 0.12), 0.008, 0.008, cord, verts=5)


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
