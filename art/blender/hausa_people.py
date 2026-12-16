# Hausa cast (12/11, plan notes/hausa-plan.md), same Sims-style rig + render as igbo_people.py / yoruba_people.py.
#
#   blender -b -P art/blender/hausa_people.py -- <out_dir> [talk|walker|backdrop|inna]
#
#   talk      woman (Amina) / ugo (Musa) / elder (Malam Garba): stand, cheer, oops, waveA, waveB -> public/world/hausa/talk
#   walker    Musa from above: ugo_back / ugo_side / ugo_front                                  -> public/world/hausa/place
#   backdrop  elder, woman, dancer_a/_b (Sani with the kalangu talking drum)                     -> public/world/hausa/backdrop
#   inna      Inna (the mother in the kitchen): stand / cheer / oops / wave                      -> public/world/hausa/talk
# Clothes (art/HAUSA_RESEARCH.md): men in a long riga / jallabiya shirt over trousers with a round embroidered hula cap;
# an elder in the wide babban riga gown + a white turban (rawani); women in a zani wrapper + matching blouse with a
# gyale veil over the head and shoulders. The kalangu is an hourglass talking drum held under the arm.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
_YO = open(os.path.join(HERE, 'yoruba_people.py'), encoding='utf-8').read()
exec(_YO[:_YO.index('def bisi(g):')])             # argv / OUT, render(), build(), kit(), adire(), gele()


def veil(g, x, m, z=1.8):
    """gyale: a light veil over the head, falling over the shoulders."""
    g['lathe']([(0.0, z + 0.26), (0.15, z + 0.24), (0.2, z + 0.12), (0.2, z - 0.02), (0.24, z - 0.16), (0.32, z - 0.28),
                (0.34, z - 0.36)], m, (x, 0.02, 0), sy=0.86, open_back=(48, 312), name='Gyale')


def hula(g, x, base, line):
    """hula: a round cap, stiff, with embroidered rings."""
    lathe, mat = g['lathe'], g['mat']
    cap = g['print_mat']('Hula', 'stripes', [base, line, base, base], scale=16)
    lathe([(0.0, 2.05), (0.14, 2.04), (0.165, 1.98), (0.168, 1.9), (0.0, 1.9)], cap, (x, 0.0, 0), name='Hula')


def amina(g):
    """Amina: girl guide (woman role). Green + gold zani wrapper and blouse, a pale rose gyale veil."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#7a4a30'
    r, x = 'igbo', 0.0
    cloth = print_mat('AminaZani', 'ankara', ['#1f6b4a', '#e0b030', '#1f6b4a', '#f1e6c8'], scale=6)
    body(r, True, cloth, short_sleeve=False, shoe_mat=mat('AminaSlip', '#7a3a2a', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.14, 1.56), (0.21, 1.47), (0.22, 1.3), (0.2, 1.1), (0.2, 1.0), (0.0, 1.0)], cloth, (x, 0, 0), sy=0.72)
    lathe([(0.2, 1.06), (0.22, 0.7), (0.24, 0.3), (0.26, 0.04), (0.0, 0.04)], cloth, (x, 0, 0), sy=0.74, name='Zani')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#140c08', lumpy=0.0)
    veil(g, x, mat('Gyale', '#d98fa0', rough=0.85, sheen=0.4))


def musa(g):
    """Musa: boy guide (ugo role). Sky-blue jallabiya to the knees, white trousers, white hula cap with blue rings."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#6a3e24'
    r, x = 'igbo', 0.0
    shirt = mat('MusaRiga', '#8fc0e0', rough=0.75, sheen=0.3)
    body(r, False, shirt, legs_mat=mat('MusaWando', '#efe9dc', rough=0.75), shoe_mat=mat('MusaShoes', '#3a2416', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.25, 1.46), (0.25, 1.2), (0.26, 0.9), (0.28, 0.62), (0.0, 0.62)], shirt, (x, 0, 0), sy=0.75, name='Jallabiya')
    ball((x, -0.12, 1.5), (0.05, 0.02, 0.1), mat('Placket', '#2a5a8a', rough=0.6), sub=1)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#120a06')
    hula(g, x, '#f2efe6', '#2a5a8a')


def garba(g):
    """Malam Garba: the elder. Wide cream babban riga with a green embroidered chest, white rawani turban, prayer beads."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    import bpy
    g['SKIN']['igbo'] = '#5a3422'
    r, x = 'igbo', 0.0
    riga = mat('BabbanRiga', '#efe7d2', rough=0.6, sheen=0.5)
    body(r, False, riga, legs_mat=riga, shoe_mat=mat('ElderShoes', '#5a2a1a', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.26, 1.55), (0.44, 1.47), (0.47, 1.36), (0.44, 1.0), (0.41, 0.6), (0.39, 0.22), (0.0, 0.22)], riga, (x, 0, 0), sy=0.46, seg=10, name='Riga')
    emb = mat('RigaEmb', '#2f6b4a', rough=0.5)
    ball((x, -0.198, 1.3), (0.1, 0.006, 0.22), emb, sub=2)                          # the embroidered chest panel, flat on the gown
    gold = mat('RigaGold', '#d9a520', rough=0.4)
    for k in range(10):                                                              # a spiral of gold stitches on the chest
        a = k / 10 * math.tau
        ball((x + 0.055 * math.cos(a), -0.205, 1.32 + 0.1 * math.sin(a)), (0.014, 0.005, 0.014), gold, sub=1)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#d8d2c8')
    ball((x, -0.05, 1.7), (0.1, 0.09, 0.07), mat('ElderBeard', '#d6d0c4', rough=0.9), sub=2)
    tur = mat('Rawani', '#f6f4ee', rough=0.8, sheen=0.3)
    for i, (z, rr, tilt) in enumerate([(1.9, 0.175, 4), (1.96, 0.18, -5), (2.02, 0.17, 6), (2.08, 0.15, -3), (2.13, 0.11, 2)]):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.05, location=(x, 0.01, z),
                                         rotation=(math.radians(tilt), 0, math.radians(i * 30)))
        g['link'](bpy.context.object, tur, 1)
    tube((x - 0.12, 0.06, 1.88), (x - 0.18, 0.06, 1.5), 0.04, 0.03, tur, verts=8)   # the tail of the turban under the chin
    wood = mat('Carbi', '#5a3a1e', rough=0.4)
    for k in range(14):                                                              # prayer beads (carbi) in the right hand
        a = k / 14 * math.tau
        ball((x + 0.36 + 0.05 * math.cos(a), -0.2, 0.98 + 0.09 * math.sin(a)), (0.017,) * 3, wood, sub=1)


def inna(g):
    """Inna: the mother who cooks. Deep red and blue zani + blouse, a dark blue veil."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#5e3826'
    r, x = 'igbo', 0.0
    cloth = print_mat('InnaZani', 'ankara', ['#8a1c2c', '#2c4590', '#8a1c2c', '#e8c070'], scale=5)
    body(r, True, cloth, short_sleeve=False, shoe_mat=mat('InnaSlip', '#3a2416', rough=0.5), x=x)
    lathe([(0.05, 1.6), (0.15, 1.56), (0.23, 1.46), (0.25, 1.28), (0.25, 1.06), (0.0, 1.06)], cloth, (x, 0, 0), sy=0.75)
    lathe([(0.25, 1.1), (0.27, 0.7), (0.29, 0.3), (0.3, 0.04), (0.0, 0.04)], cloth, (x, 0, 0), sy=0.76, name='Zani')
    head((x, 0, 1.8), g['SKIN'][r], True, r)
    hair_short(x, 1.8, '#140c08', lumpy=0.0)
    veil(g, x, mat('InnaGyale', '#1d2f6b', rough=0.85, sheen=0.3))


def sani(g):
    """Sani: the drummer (obinna role). Ochre riga, hula; a kalangu (hourglass talking drum) under the left arm."""
    mat, print_mat, lathe, ball, tube, body, head, hair_short = kit(g)
    g['SKIN']['igbo'] = '#4e2d1e'
    r, x = 'igbo', 0.0
    top = mat('SaniRiga', '#c8862e', rough=0.75, sheen=0.2)
    body(r, False, top, legs_mat=mat('SaniWando', '#efe9dc', rough=0.75), shoe_mat=mat('SaniShoes', '#2a1a10', rough=0.5), x=x)
    lathe([(0.06, 1.6), (0.18, 1.56), (0.24, 1.46), (0.24, 1.2), (0.25, 0.9), (0.26, 0.7), (0.0, 0.7)], top, (x, 0, 0), sy=0.75)
    head((x, 0, 1.8), g['SKIN'][r], False, r)
    hair_short(x, 1.8, '#120a06')
    hula(g, x, '#2f6b4a', '#e0b030')
    wood = mat('DrumWood', '#7a4a26', rough=0.5); skin = mat('DrumSkin', '#e6d3a8', rough=0.7); cord = mat('Cord', '#c8a878', rough=0.8)
    dz, dx = 1.12, x + 0.26
    drum = lathe([(0.15, -0.26), (0.09, -0.1), (0.07, 0.0), (0.09, 0.1), (0.15, 0.26)], wood, (0, 0, 0), name='Kalangu')
    drum.rotation_euler = (0, math.radians(90), math.radians(-20)); drum.location = (dx, -0.08, dz)
    for s in (-1, 1):
        cap = lathe([(0.0, 0.0), (0.152, 0.0)], skin, (0, 0, 0), name='DrumHead'); cap.rotation_euler = drum.rotation_euler
        cap.location = (dx + s * 0.26 * math.cos(math.radians(-20)), -0.08 + s * 0.26 * math.sin(math.radians(-20)), dz)
    for k in range(14):
        a = k / 14 * math.tau
        p0 = (dx - 0.24, -0.08 + 0.13 * math.cos(a), dz + 0.13 * math.sin(a)); p1 = (dx + 0.24, -0.08 + 0.13 * math.cos(a), dz + 0.13 * math.sin(a))
        tube(p0, p1, 0.006, 0.006, cord, verts=4, sub=0)
    tube((dx + 0.25, -0.16, 1.32), (dx + 0.12, -0.2, 1.22), 0.012, 0.012, mat('Stick', '#4a2f1c', rough=0.6), verts=6)


mode = argv[1] if len(argv) > 1 else 'backdrop'
if mode == 'walker':
    for name, yaw in (('ugo_back', 180), ('ugo_side', -90), ('ugo_front', 0)):
        render(build('stand', musa), name, yaw=yaw, elev=24)
elif mode in ('talk', 'inna', 'woman', 'ugo', 'elder'):
    who = {'talk': [('woman', amina), ('ugo', musa), ('elder', garba)], 'inna': [('inna', inna)],
           'woman': [('woman', amina)], 'ugo': [('ugo', musa)], 'elder': [('elder', garba)]}[mode]
    for name, fn in who:
        for pose in ('stand', 'cheer', 'oops', 'waveA', 'waveB'):
            render(build(pose, fn), name if pose == 'stand' else f'{name}_{pose}')
else:
    for name, pose, fn in [('elder', 'stand', garba), ('woman', 'stand', amina), ('dancer_a', 'danceA', sani), ('dancer_b', 'danceB', sani)]:
        render(build(pose, fn), name)
print('done', OUT)
