# The corner shop act-scene (Igbo stage 4 "Ụlọ ahịa", 12/09: "complete the Igbo lessons"). Emeka's little shop:
# the learner's OWN character minds the counter. Customers ask for things ("Nye m ncha"), you put things away
# ("Tinye ncha n'elu shelf": on the shelf / in the basket / under the bench), you pick the cup by its colour
# ("Weta iko uhie") and you pay with ₦10 notes ("Ọ bụ naịra iri atọ"). Layers with one camera, like the food stall:
#   shop.webp             the shop: back wall with stocked shelves, the empty bottom shelf, the big basket, the bench
#   shop_counter.webp     the counter (transparent, drawn IN FRONT of you)
#   shop_<item>.webp      soap, bread, eggs, oil, rice, sugar, money, cup_red / cup_white / cup_black / cup_yellow
# + src/features/lessons/art/act_shop.json: tap boxes, stands, the customer's spot, drop places, draw depths.
#
#   blender -b -P art/blender/igbo_shop.py -- <out_dir> <percent> <json_path>
import sys, os, math, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT_DIR = os.path.abspath(_a[0] if _a else 'shop_out')
SJSON = os.path.abspath(_a[2]) if len(_a) > 2 else None
sys.argv = ['blender', '--', OUT_DIR, _a[1] if len(_a) > 1 else '100', 'none']
exec(open(os.path.join(HERE, 'igbo_places.py'), encoding='utf-8').read().split('# ── shared palette')[0])
random.seed(41)

# ── materials ────────────────────────────────────────────────────────────────
FLOOR = noisy('ShopFloor', '#9c8a76', '#8a7864', scale=26, detail=4, rough=0.9)        # worn cement
WALL = noisy('ShopWall', '#e9d9a8', '#dccb96', scale=8, detail=3, rough=0.9)           # cream plaster
BAND = mat('ShopBand', '#2f7d5a', 0.7)                                                 # green paint band
WOOD = noisy('SWood', '#8a5a30', '#7a4a26', scale=26, rough=0.55)
WOODD = noisy('SWoodDark', '#5c3820', '#4e2e18', scale=26, rough=0.6)
COUNTER = noisy('CounterPaint', '#2f6fae', '#2a64a0', scale=18, rough=0.7)              # blue painted counter
TOPW = noisy('CounterTop', '#a8703c', '#946036', scale=30, rough=0.5)
TIN = mat('Tin', '#c9ccd0', 0.35)
BASK = stripes('SBasket', ['#d4a35a', '#a87635'], scale=18)
SOAPB = mat('SoapBlue', '#3a7bd5', 0.5)
SOAPW = mat('SoapWhite', '#f3f1ea', 0.6)
CRUST = mat('Crust', '#b8742e', 0.6)
CRUMB = mat('Crumb', '#ecd29a', 0.8)
TRAY = mat('EggTray', '#b9a88a', 0.95)
EGG = mat('Egg', '#f2e3c9', 0.5)
OIL = mat('PalmOil', '#c2401a', 0.15)
CAP = mat('Cap', '#e8c13a', 0.4)
SACK = mat('Sack', '#efe9dc', 0.95)
SACKS = mat('SackStripe', '#c23a2a', 0.8)
SUGAR = mat('SugarBox', '#f6f4ef', 0.6)
SUGARB = mat('SugarBand', '#2952a3', 0.5)
NOTE = mat('Naira10', '#d98a5a', 0.7)
NOTE2 = mat('Naira10b', '#c47448', 0.7)
CUPS = {'red': mat('CupRed', '#d42a2a', 0.35), 'white': mat('CupWhite', '#f5f5f2', 0.35),
        'black': mat('CupBlack', '#202020', 0.35), 'yellow': mat('CupYellow', '#f2c22a', 0.35)}
DECO = [mat('DecoA', '#d9442b', 0.4), mat('DecoB', '#2f8f4e', 0.4), mat('DecoC', '#f0b72e', 0.4), mat('DecoD', '#3a6fc4', 0.4),
        mat('DecoE', '#efefe8', 0.5)]

# ── the shop (back layer) ────────────────────────────────────────────────────
W = 9.0
plane((0, 1.2, 0), W, 7, FLOOR, name='Floor')
box((0, 3.1, 1.8), (W, 0.25, 3.6), WALL, bevel=0, name='BackWall')
box((0, 2.97, 0.35), (W, 0.02, 0.7), BAND, bevel=0, name='WallBand')
for x in (-4.3, 4.3):
    box((x, 1.6, 1.8), (0.25, 3.2, 3.6), WALL, bevel=0, name='SideWall')
# stocked shelves on the back wall (decor: tins, bottles, packets in many colours)
SHELF_Y = 2.82
for z in (1.35, 1.8, 2.25):
    box((0.4, SHELF_Y, z), (5.6, 0.42, 0.05), WOOD, name='Shelf')
    x = -2.25
    while x < 3.1:
        kind = random.random()
        m_ = random.choice(DECO)
        if kind < 0.4:
            cyl((x, SHELF_Y, z + 0.13), 0.07, 0.22, TIN, name='Tin'); cyl((x, SHELF_Y - 0.071, z + 0.13), 0.071, 0.14, m_, name='TinLabel')
            x += 0.18
        elif kind < 0.7:
            cyl((x, SHELF_Y, z + 0.15), 0.055, 0.26, m_, name='Bottle'); cyl((x, SHELF_Y, z + 0.31), 0.025, 0.07, m_, name='Neck')
            x += 0.15
        else:
            box((x + 0.05, SHELF_Y, z + 0.14), (0.2, 0.12, 0.26), m_, bevel=0.005, name='Packet')
            x += 0.26
for x in (-2.4, 3.2):
    box((x, SHELF_Y + 0.12, 1.8), (0.05, 0.15, 1.0), WOODD, bevel=0, name='ShelfSide')
# the EMPTY bottom shelf (left): where you put things "n'elu shelf" (on the shelf)
BSX, BSY, BSZ = -2.7, 2.75, 0.75
box((BSX, BSY, BSZ), (1.3, 0.45, 0.05), WOOD, name='BottomShelf')
for dx in (-0.6, 0.6):
    box((BSX + dx, BSY, BSZ / 2), (0.05, 0.4, BSZ), WOODD, bevel=0, name='BottomShelfLeg')
# the cup shelf behind the counter (the four coloured cups sit here)
CUX, CUY, CUZ = 0.15, 2.7, 0.8
box((CUX, CUY, CUZ), (1.9, 0.42, 0.05), WOOD, name='CupShelf')
for dx in (-0.9, 0.9):
    box((CUX + dx, CUY, CUZ / 2), (0.05, 0.38, CUZ), WOODD, bevel=0, name='CupShelfLeg')
# the big basket on the floor (left front): "n'ime nkata" (in the basket)
BKX, BKY = 3.45, 1.45
cyl((BKX, BKY, 0.24), 0.36, 0.48, BASK, verts=28, name='BigBasket')
cyl((BKX, BKY, 0.47), 0.3, 0.02, mat('BasketIn', '#6e4a22', 0.9), verts=28, name='BasketInside')
# the bench (right, by the wall): "n'okpuru oche" (under the bench)
BNX, BNY, BNZ = -2.85, 1.35, 0.5
box((BNX, BNY, BNZ), (0.42, 1.1, 0.06), WOOD, name='BenchTop')
for dy in (-0.45, 0.45):
    box((BNX, BNY + dy, BNZ / 2), (0.38, 0.06, BNZ), WOODD, bevel=0, name='BenchLeg')
# a door frame of light on the right side wall (the street outside)
box((4.17, 1.0, 1.1), (0.02, 1.0, 2.0), mat('Doorway', '#f7e6b8', 0.5), bevel=0, name='Doorway')

# the counter: you stand behind it; customers come to its right end
TY, TH = 0.55, 0.85
Z = TH + 0.03
counter = [box((-0.35, TY, TH / 2), (3.8, 0.65, TH), COUNTER, bevel=0.01, name='CounterBody'),
           box((-0.35, TY, TH + 0.015), (3.9, 0.72, 0.03), TOPW, bevel=0.005, name='CounterTop'),
           box((-0.35, TY - 0.33, TH * 0.55), (3.82, 0.02, 0.06), mat('CounterStripe', '#f0d040', 0.6), bevel=0, name='Stripe')]

# ── props (each its own layer) ───────────────────────────────────────────────
X = {'soap': -1.95, 'bread': -1.37, 'eggs': -0.79, 'oil': -0.27, 'rice': 0.25, 'sugar': 0.8}
IY = TY + 0.05
ITEMS = {}
o = []
for k in range(3):                                          # ncha: three wrapped soap bars
    o.append(box((X['soap'] + (k - 1) * 0.13, IY, Z + 0.04), (0.11, 0.2, 0.08), SOAPB if k != 1 else SOAPW, bevel=0.01, name='Soap'))
ITEMS['soap'] = o
o = [box((X['bread'], IY, Z + 0.1), (0.42, 0.2, 0.18), CRUMB, bevel=0.04, name='Loaf')]          # achịcha: a loaf
o.append(box((X['bread'], IY, Z + 0.19), (0.4, 0.19, 0.04), CRUST, bevel=0.03, name='LoafTop'))
ITEMS['bread'] = o
o = [box((X['eggs'], IY, Z + 0.02), (0.36, 0.3, 0.04), TRAY, bevel=0.005, name='EggTray')]        # akwa: a tray of eggs
for i in range(3):
    for j in range(2):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.05, location=(X['eggs'] + (i - 1) * 0.11, IY + (j - 0.5) * 0.12, Z + 0.08))
        e = bpy.context.object; e.scale = (1, 1, 1.25); link(e, EGG); [setattr(p, 'use_smooth', True) for p in e.data.polygons]; o.append(e)
ITEMS['eggs'] = o
o = [cyl((X['oil'], IY, Z + 0.16), 0.08, 0.32, OIL, verts=20, name='OilBottle'),                  # mmanụ: a bottle of palm oil
     cyl((X['oil'], IY, Z + 0.36), 0.035, 0.09, OIL, verts=12, name='OilNeck'),
     cyl((X['oil'], IY, Z + 0.415), 0.04, 0.03, CAP, verts=12, name='OilCap')]
ITEMS['oil'] = o
o = [box((X['rice'], IY, Z + 0.15), (0.36, 0.24, 0.3), SACK, bevel=0.06, name='RiceSack'),         # osikapa: a small sack of rice
     box((X['rice'], IY - 0.121, Z + 0.15), (0.3, 0.005, 0.06), SACKS, bevel=0, name='SackStripe'),
     ball((X['rice'], IY, Z + 0.31), (0.06, 0.06, 0.05), SACK, name='SackTie')]
ITEMS['rice'] = o
o = [box((X['sugar'], IY, Z + 0.12), (0.22, 0.14, 0.24), SUGAR, bevel=0.005, name='SugarBox'),     # shuga: a box of sugar cubes
     box((X['sugar'], IY - 0.071, Z + 0.12), (0.22, 0.004, 0.07), SUGARB, bevel=0, name='SugarBand')]
ITEMS['sugar'] = o
MX, MY = 1.25, TY - 0.05                                     # ego: your ₦10 notes at the counter's right end
ITEMS['money'] = [box((MX + k * 0.02, MY, Z + 0.004 + k * 0.004), (0.2, 0.1, 0.004), NOTE if k % 2 else NOTE2, bevel=0,
                      name='Note', rot=(0, 0, math.radians(-10 + k * 9))) for k in range(4)]
CX = {'cup_red': CUX - 0.66, 'cup_white': CUX - 0.22, 'cup_black': CUX + 0.22, 'cup_yellow': CUX + 0.66}
for k, x in CX.items():                                       # iko: four plastic cups, one per colour
    m_ = CUPS[k[4:]]
    ITEMS[k] = [cyl((x, CUY, CUZ + 0.12), 0.09, 0.2, m_, verts=20, name='Cup'),
                cyl((x, CUY, CUZ + 0.222), 0.095, 0.015, m_, verts=20, name='CupRim')]

S = 1.4                                                       # make things read at phone size
for k, objs in ITEMS.items():
    if k in X: cx, cy, cz = X[k], IY, Z
    elif k in CX: cx, cy, cz = CX[k], CUY, CUZ
    else: cx, cy, cz = MX, MY, Z
    for ob in objs:
        ob.scale = tuple(v * S for v in ob.scale)
        ob.location.x = cx + (ob.location.x - cx) * S; ob.location.y = cy + (ob.location.y - cy) * S
        ob.location.z = cz + (ob.location.z - cz) * S

# ── light + camera ───────────────────────────────────────────────────────────
daylight(2.2, '#bcd6ee', 0.8)
ld = bpy.data.lights.new('Fill', 'AREA'); ld.energy = 320; ld.size = 6; ld.color = (1.0, 0.95, 0.88)
lo = bpy.data.objects.new('Fill', ld); scene.collection.objects.link(lo); lo.location = (0, -3.0, 2.9)
lo.rotation_euler = (Vector((0, 1.5, 0.8)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
bl = bpy.data.lights.new('Bulb', 'POINT'); bl.energy = 80; bl.color = (1.0, 0.85, 0.6); bl.shadow_soft_size = 0.2
bo = bpy.data.objects.new('Bulb', bl); scene.collection.objects.link(bo); bo.location = (0.2, 1.6, 2.5)
cam = camera((0.0, -3.4, 2.75), (0.0, 1.5, 0.8), 26)
setup_render(960, 600, 64)

# ── layout data for the app ──────────────────────────────────────────────────
KID = 1.45
def feet(x, y):
    return figure_at(cam, x, y, KID)

BEHIND = TY + 0.6
def place(x, y, z):                                            # where a put-away thing lands (bottom centre, % of frame)
    p = pt(cam, (x, y, z)); return {'x': p[0], 'y': p[1], 'depth': pt(cam, (x, y, 0))[1]}

out = {
    'w': 960, 'h': 600,
    'npc': figure_at(cam, 2.0, 0.3, 1.72),                            # the customer, at the counter's right end
    'stand': {
        'start': feet(-0.3, BEHIND),
        'host': feet(1.55, 0.95),                                      # at the counter's end, facing the customer
        **{k: feet(x, BEHIND) for k, x in X.items()},
        **{k: feet(x, CUY - 0.55) for k, x in CX.items()},
        'money': feet(MX - 0.3, BEHIND),
        'shelf': feet(BSX + 0.45, BSY - 0.6),
        'basket': feet(BKX - 0.6, BKY + 0.25),
        'bench': feet(BNX + 0.55, BNY + 0.1),
    },
    'spots': {
        **{k: boxpct(cam, cuboid(x - 0.33, x + 0.33, IY - 0.3, IY + 0.3, Z, Z + 0.45)) for k, x in X.items()},
        **{k: boxpct(cam, cuboid(x - 0.2, x + 0.2, CUY - 0.2, CUY + 0.2, CUZ, CUZ + 0.4)) for k, x in CX.items()},
        'money': boxpct(cam, cuboid(MX - 0.25, MX + 0.3, MY - 0.2, MY + 0.2, Z, Z + 0.1)),
        'shelf': boxpct(cam, cuboid(BSX - 0.65, BSX + 0.65, BSY - 0.25, BSY + 0.25, BSZ - 0.1, BSZ + 0.45)),
        'basket': boxpct(cam, cuboid(BKX - 0.45, BKX + 0.45, BKY - 0.45, BKY + 0.45, 0.0, 0.55)),
        'bench': boxpct(cam, cuboid(BNX - 0.25, BNX + 0.25, BNY - 0.6, BNY + 0.6, 0.0, BNZ + 0.1)),
    },
    'props': {
        **{k: boxpct(cam, cuboid(x - 0.3, x + 0.3, IY, IY, Z, Z + 0.45)) for k, x in X.items()},
        **{k: boxpct(cam, cuboid(x - 0.14, x + 0.14, CUY, CUY, CUZ, CUZ + 0.33)) for k, x in CX.items()},
        'money': boxpct(cam, cuboid(MX - 0.16, MX + 0.2, MY, MY, Z, Z + 0.03)),
    },
    'places': {'shelf': place(BSX, BSY, BSZ + 0.03), 'basket': place(BKX, BKY, 0.42), 'bench': place(BNX, BNY - 0.15, 0.0)},
    'depth': {**{k: pt(cam, (x, IY, 0))[1] for k, x in X.items()}, **{k: pt(cam, (x, CUY, 0))[1] for k, x in CX.items()},
              'money': pt(cam, (MX, MY, 0))[1], 'counter': pt(cam, (0, TY - 0.36, 0))[1]},
    'seatDrop': 0.3,
}

# ── render the layers ────────────────────────────────────────────────────────
ALL = {'counter': counter, **ITEMS}
props_objs = [o for v in ALL.values() for o in v]

def render(name, show, transparent):
    for o in bpy.data.objects:
        if o.type == 'MESH':
            o.hide_render = o in props_objs and o not in show
            o.is_holdout = False
    if transparent:
        for o in bpy.data.objects:
            if o.type == 'MESH' and o not in show:
                o.hide_render = False if (o not in props_objs or o in counter) else True
                o.is_holdout = True
    scene.render.film_transparent = transparent
    scene.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    scene.render.filepath = os.path.join(OUT_DIR, name + '.webp')
    bpy.ops.render.render(write_still=True)
    print('rendered', name, os.path.getsize(scene.render.filepath) // 1024, 'KB')

os.makedirs(OUT_DIR, exist_ok=True)
render('shop', [], False)
for k in ALL:
    render('shop_' + k, ALL[k], True)
if SJSON:
    os.makedirs(os.path.dirname(SJSON), exist_ok=True)
    json.dump(out, open(SJSON, 'w'), indent=1)
print(json.dumps(out)[:600])
print('done shop')
