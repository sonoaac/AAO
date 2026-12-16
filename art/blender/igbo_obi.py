# The Obi compound act-scene (user 12/08: "ok now start the stage 2 act scenes"). The yard in front of the
# elder's Obi, where the learner's OWN character does what the host says (Stage 2: welcome, please / thank you,
# sorry, Obinna's dance, the kola nut). Rendered as layers with one camera, like igbo_school.py:
#   obi.webp          the yard: the Obi wall with its door + thatch eave, the elder's chair, the udu water pot,
#                     the kola stand, the dance mat, your stool
#   obi_table.webp    the low carved table in front of your stool (transparent): drawn IN FRONT of your character,
#                     so lowering the character behind it reads as sitting down
#   obi_cup / obi_kola / obi_yam / obi_basket .webp   props (transparent), moved by the app
# + src/features/lessons/art/act_obi.json: tap boxes, where your character stands for each action, the host's spot.
#
#   blender -b -P art/blender/igbo_obi.py -- <out_dir> <percent> <json_path>
import sys, os, math, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT_DIR = os.path.abspath(_a[0] if _a else 'obi_out')
OBI_JSON = os.path.abspath(_a[2]) if len(_a) > 2 else None
sys.argv = ['blender', '--', OUT_DIR, _a[1] if len(_a) > 1 else '100', 'none']
exec(open(os.path.join(HERE, 'igbo_places.py'), encoding='utf-8').read().split('# ── shared palette')[0])
random.seed(7)

# ── materials ────────────────────────────────────────────────────────────────
EARTH = noisy('YardEarth', '#c98a55', '#b5743f', scale=30, detail=4, rough=0.95)
MUD = noisy('ObiMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)
MUDL = noisy('ObiMudLight', '#d9a06a', '#cf9560', scale=9, detail=3, rough=0.95)
ULI = mat('Uli', '#2a1a14', 0.9)
WHITE = mat('Nzu', '#f1ebdd', 0.9)
THATCH = noisy('Thatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)
THATCHD = noisy('ThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)
DARK = mat('DoorDark', '#2a1810', 0.95)
WOOD = noisy('Wood', '#7a4a26', '#8c5a30', scale=26, rough=0.55)
WOODD = noisy('WoodDark', '#4e2e18', '#5c3820', scale=26, rough=0.6)
CLAY = noisy('Clay', '#9a4e2c', '#874226', scale=14, rough=0.75)
CALAB = noisy('Calabash', '#d9b45e', '#c9a24c', scale=10, rough=0.6)
KOLA = mat('Kola', '#b9506a', 0.5)
KOLAW = mat('KolaWhite', '#e9d6b8', 0.6)
YAM = noisy('YamSkin', '#8a6440', '#5e3f24', scale=40, detail=8, rough=1.0)
YAMC = mat('YamCut', '#f1e6cc', 0.8)
BASK = stripes('Basket', ['#d4a35a', '#a87635', '#d4a35a', '#8a3a2a'], scale=14)
ORANGE = mat('Orange', '#e8862a', 0.5)
MATM = stripes('Mat', ['#e3b54a', '#c0392b', '#e3b54a', '#1f5f99', '#f2e6c8'], scale=3.5)
LEAF = mat('Leaf', '#4f8a3a', 0.7)

# ── the yard (back layer) ────────────────────────────────────────────────────
W = 9.0
plane((0, 1.2, 0), W, 7, EARTH, name='Yard')
# the Obi: a long mud wall with a doorway, a darker plinth, uli bands and a deep thatch eave
box((0, 3.1, 1.25), (W, 0.25, 2.5), MUD, bevel=0, name='ObiWall')
box((0, 2.95, 0.18), (W, 0.12, 0.36), MUDL, bevel=0.01, name='Plinth')     # the bench-plinth along the wall
DOORX = -0.55
box((DOORX, 2.97, 0.95), (0.95, 0.04, 1.9), DARK, bevel=0, name='Doorway')
for (cx, sx, cz, sz) in ((DOORX - 0.52, 0.1, 1.0, 2.0), (DOORX + 0.52, 0.1, 1.0, 2.0), (DOORX, 1.14, 1.98, 0.12)):
    box((cx, 2.94, cz), (sx, 0.08, sz), WOODD, name='DoorFrame')
for k in range(-6, 7):                                                   # uli band: little triangles under the eave
    if abs(k * 0.62 - DOORX) < 0.7: continue
    cone((k * 0.62, 2.97, 1.9), 0.12, 0.0, 0.02, ULI, verts=3, rot=(math.radians(90), 0, math.radians(180)), name='UliTri')
    cone((k * 0.62 + 0.31, 2.97, 1.62), 0.06, 0.0, 0.02, WHITE, verts=12, rot=(math.radians(90), 0, 0), name='UliDot')
box((0, 2.97, 1.42), (W, 0.02, 0.05), ULI, bevel=0, name='UliLine')
# thatch eave sloping down toward us, with a fringe and three posts
eave = box((0, 2.35, 2.62), (W, 1.9, 0.18), THATCH, bevel=0.02, name='Eave', rot=(math.radians(-16), 0, 0))
box((0, 1.47, 2.33), (W, 0.12, 0.22), THATCHD, bevel=0.02, name='EaveFringe')
for x in (-3.6, 3.6):
    cyl((x, 1.55, 1.15), 0.08, 2.3, WOODD, verts=10, name='Post')
# the elder's carved chair under the eave (right), and a low stand with the udu + calabash (left)
CHX, CHY = 2.35, 2.45
box((CHX, CHY, 0.45), (0.7, 0.6, 0.08), WOOD, name='ChairSeat')
box((CHX, CHY + 0.28, 0.95), (0.7, 0.08, 1.0), WOOD, name='ChairBack')
for dx in (-0.32, 0.32):
    box((CHX + dx, CHY, 0.68), (0.06, 0.6, 0.06), WOODD, name='ChairArm')
    for dy in (-0.25, 0.25):
        box((CHX + dx, CHY + dy, 0.22), (0.07, 0.07, 0.44), WOODD, bevel=0.005, name='ChairLeg')
for k in range(4):
    box((CHX - 0.24 + k * 0.16, CHY + 0.235, 1.2), (0.05, 0.01, 0.3), ULI, bevel=0, name='ChairCarve')
PX, PY = -2.55, 2.35                                                      # the udu (clay water pot)
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.32, location=(PX, PY, 0.36))
udu = bpy.context.object; udu.scale = (1, 1, 1.05); link(udu, CLAY); [setattr(p, 'use_smooth', True) for p in udu.data.polygons]
cyl((PX, PY, 0.72), 0.13, 0.12, CLAY, name='UduNeck')
cyl((PX, PY, 0.04), 0.22, 0.08, CLAY, name='UduRing')
# a small stool next to the pot, where the cup sits
CSX, CSY = PX + 0.55, PY - 0.25
cyl((CSX, CSY, 0.2), 0.16, 0.4, WOOD, verts=20, name='CupStool')
# the kola stand (left of the door): a low carved stand
KX, KY = -1.55, 2.5
cyl((KX, KY, 0.25), 0.2, 0.5, WOODD, verts=20, name='KolaStand')
cyl((KX, KY, 0.52), 0.26, 0.05, WOOD, verts=24, name='KolaStandTop')
# the dance mat (ute) in the yard, centre right
MX, MY = 0.85, 1.05
plane((MX, MY, 0.005), 1.3, 0.8, MATM, name='DanceMat')
# YOUR stool, left-centre (room) + the low table in front of it (front layer)
SX, SY = -1.25, 0.95
cyl((SX, SY, 0.18), 0.2, 0.36, WOOD, verts=20, name='MyStool')
cyl((SX, SY, 0.37), 0.24, 0.04, WOOD, verts=24, name='MyStoolTop')
TBX, TBY, TBH = SX, SY - 0.42, 0.5
table = [box((TBX, TBY, TBH), (0.95, 0.42, 0.05), WOOD, name='TableTop'),
         box((TBX, TBY - 0.19, TBH / 2), (0.95, 0.04, TBH), WOODD, bevel=0.004, name='TableFront')]
for k in range(5):
    table.append(box((TBX - 0.36 + k * 0.18, TBY - 0.215, TBH / 2), (0.06, 0.01, TBH * 0.7), ULI, bevel=0, name='TableCarve'))
# a plantain and a pot plant at the edges
for (x, y) in ((-3.95, 1.9), (3.9, 2.0)):
    cyl((x, y, 0.6), 0.06, 1.2, mat('Stem', '#6c8a3a', 0.8), verts=8, name='Stem')
    for a in range(5):
        th = a * 1.25
        box((x + 0.35 * math.cos(th), y + 0.35 * math.sin(th), 1.25), (0.75, 0.22, 0.02), LEAF, bevel=0, name='PlantainLeaf',
            rot=(0, math.radians(-25), th))

# ── props (each its own layer) ───────────────────────────────────────────────
def calabash_cup(x, y, z):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.11, location=(x, y, z + 0.06))
    c = bpy.context.object; c.scale = (1.3, 1.3, 0.85); link(c, CALAB); [setattr(p, 'use_smooth', True) for p in c.data.polygons]
    return [c, cyl((x, y, z + 0.115), 0.085, 0.01, mat('Water', '#5f9fd0', 0.2), name='CupWater')]
cup = calabash_cup(CSX, CSY, 0.4)
# the kola bowl (okwa ọjị): a carved wooden bowl with red and white kola nuts
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.2, location=(KX, KY, 0.62))
bowl = bpy.context.object; bowl.scale = (1, 1, 0.45); link(bowl, WOOD); [setattr(p, 'use_smooth', True) for p in bowl.data.polygons]
kola = [bowl, cyl((KX, KY, 0.53), 0.08, 0.04, WOODD, name='BowlFoot')]
for k in range(4):
    a = k * 1.6
    kola.append(ball((KX + 0.07 * math.cos(a), KY + 0.07 * math.sin(a), 0.7), (0.06, 0.045, 0.04), KOLA if k % 2 == 0 else KOLAW, name='KolaNut'))
# a big yam tuber lying in the yard (right front)
YX, YY = 2.45, 0.6
yam = []
for k, (dx, r) in enumerate(((-0.24, 0.085), (-0.08, 0.11), (0.08, 0.115), (0.22, 0.095))):   # a long knobbly tuber
    yam.append(ball((YX + dx, YY + dx * 0.25, r * 0.9), (r * 1.25, r, r * 0.95), YAM, name='YamLump'))
yam.append(ball((YX + 0.33, YY + 0.08, 0.075), (0.02, 0.075, 0.07), YAMC, name='YamCut'))           # the cut white end
# Adaeze's basket (nkata), tipped over, with oranges rolled out (Ndo!)
BKX, BKY = -0.05, 1.75
bk = cone((BKX, BKY, 0.24), 0.17, 0.27, 0.36, BASK, verts=28, rot=(math.radians(78), 0, math.radians(-25)), name='Basket')
AX = (-0.413, -0.886, 0.208)                                            # the basket's axis, toward its open end
rim = cone((BKX + AX[0] * 0.185, BKY + AX[1] * 0.185, 0.24 + AX[2] * 0.185), 0.285, 0.285, 0.03, mat('BasketRim', '#8a5a24', 0.8), verts=28, rot=(math.radians(78), 0, math.radians(-25)), name='BasketRim')
inside = cone((BKX + AX[0] * 0.195, BKY + AX[1] * 0.195, 0.24 + AX[2] * 0.195), 0.24, 0.24, 0.02, mat('BasketIn', '#5a3a1a', 0.9), verts=28, rot=(math.radians(78), 0, math.radians(-25)), name='BasketIn')
basket = [bk, rim, inside]
for k in range(3):
    basket.append(ball((BKX + 0.3 + k * 0.17, BKY - 0.22 - k * 0.07, 0.07), (0.07, 0.07, 0.07), ORANGE, name='Orange'))

# ── light + camera ───────────────────────────────────────────────────────────
daylight(2.6, '#bcd6ee', 0.75)
ld = bpy.data.lights.new('Fill', 'AREA'); ld.energy = 260; ld.size = 6; ld.color = (1.0, 0.94, 0.85)
lo = bpy.data.objects.new('Fill', ld); scene.collection.objects.link(lo); lo.location = (0, -3.0, 2.8)
lo.rotation_euler = (Vector((0, 1.6, 0.6)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
cam = camera((0.0, -3.7, 1.8), (0.0, 1.6, 1.0), 30)
setup_render(960, 600, 64)

# ── layout data for the app ──────────────────────────────────────────────────
KID = 1.45
def feet(x, y):
    return figure_at(cam, x, y, KID)

out = {
    'w': 960, 'h': 600,
    'npc': figure_at(cam, 1.55, 2.0, 1.72),                            # the host (Adaeze / Ugo / the elder / Obinna)
    'stand': {                                                         # where your character stands for each action
        'seat': feet(SX + 0.02, SY + 0.02),
        'start': feet(-2.25, 0.85),                                    # just came in from the left
        'host': feet(0.75, 1.85),                                      # in front of the host
        'pot': feet(PX + 0.95, PY - 0.75),
        'kola': feet(KX + 0.55, KY - 0.65),
        'yam': feet(YX - 0.55, YY + 0.25),
        'basket': feet(BKX + 0.55, BKY - 0.35),
        'mat': feet(MX, MY + 0.05),
        'left': feet(-3.0, 1.6),
        'right': feet(3.0, 1.35),
    },
    'spots': {                                                         # tap boxes (%)
        'stool': boxpct(cam, cuboid(SX - 0.3, SX + 0.3, SY - 0.1, SY + 0.3, 0.0, 0.42)),
        'pot': boxpct(cam, cuboid(PX - 0.35, CSX + 0.2, PY - 0.4, PY + 0.3, 0.0, 0.85)),
        'kola': boxpct(cam, cuboid(KX - 0.3, KX + 0.3, KY - 0.3, KY + 0.3, 0.0, 0.8)),
        'yam': boxpct(cam, cuboid(YX - 0.45, YX + 0.45, YY - 0.25, YY + 0.25, 0.0, 0.3)),
        'basket': boxpct(cam, cuboid(BKX - 0.3, BKX + 0.85, BKY - 0.45, BKY + 0.25, 0.0, 0.45)),
        'mat': boxpct(cam, cuboid(MX - 0.65, MX + 0.65, MY - 0.4, MY + 0.4, 0.0, 0.02)),
        'left': boxpct(cam, cuboid(-3.6, -2.6, 1.1, 2.0, 0.0, 0.05)),
        'right': boxpct(cam, cuboid(2.6, 3.6, 1.0, 1.9, 0.0, 0.05)),
    },
    'props': {k: boxpct(cam, v) for k, v in {
        'cup': cuboid(CSX - 0.11, CSX + 0.11, CSY, CSY, 0.4, 0.52),
        'kola': cuboid(KX - 0.2, KX + 0.2, KY, KY, 0.53, 0.76),
        'yam': cuboid(YX - 0.33, YX + 0.33, YY, YY, 0.0, 0.2),
        'basket': cuboid(BKX - 0.25, BKX + 0.25, BKY, BKY, 0.0, 0.45),
    }.items()},
    'depth': {'cup': pt(cam, (CSX, CSY, 0))[1], 'kola': pt(cam, (KX, KY, 0))[1], 'yam': pt(cam, (YX, YY, 0))[1],
              'basket': pt(cam, (BKX, BKY, 0))[1], 'table': pt(cam, (TBX, TBY - 0.2, 0))[1]},
    'seatDrop': 0.3,
}

# ── render the layers ────────────────────────────────────────────────────────
ALL = {'table': table, 'cup': cup, 'kola': kola, 'yam': yam, 'basket': basket}
props_objs = [o for v in ALL.values() for o in v]

def render(name, show, transparent):
    for o in bpy.data.objects:
        if o.type == 'MESH':
            o.hide_render = o in props_objs and o not in show
            o.is_holdout = False
    if transparent:
        for o in bpy.data.objects:
            if o.type == 'MESH' and o not in show:
                o.hide_render = False if (o not in props_objs or o in table) else True
                o.is_holdout = True
    scene.render.film_transparent = transparent
    scene.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    scene.render.filepath = os.path.join(OUT_DIR, name + '.webp')
    bpy.ops.render.render(write_still=True)
    print('rendered', name, os.path.getsize(scene.render.filepath) // 1024, 'KB')

os.makedirs(OUT_DIR, exist_ok=True)
render('obi', [], False)
for k in ALL:
    render('obi_' + k, ALL[k], True)
if OBI_JSON:
    os.makedirs(os.path.dirname(OBI_JSON), exist_ok=True)
    json.dump(out, open(OBI_JSON, 'w'), indent=1)
print(json.dumps(out)[:900])
print('done obi')
