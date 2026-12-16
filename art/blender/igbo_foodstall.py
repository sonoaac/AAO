# The food-stall act-scene (user 12/08: "now add the food stall act scene"). A market food stall where the learner's
# OWN character helps out: a customer asks "Biko, nye m ọka" and the character picks the corn off the table and hands
# it over, then takes the money. Layers with one camera, like igbo_obi.py:
#   food.webp          the market: back screen, a neighbour's stall, the big umbrella, the ground
#   food_table.webp    the stall table (transparent): drawn IN FRONT of your character when you stand behind it
#   food_corn / food_pepper / food_plantain / food_pear / food_yam / food_money .webp   props (transparent)
# + src/features/lessons/art/act_food.json: tap boxes, where your character stands, the customer's spot, draw depths.
#
#   blender -b -P art/blender/igbo_foodstall.py -- <out_dir> <percent> <json_path>
import sys, os, math, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT_DIR = os.path.abspath(_a[0] if _a else 'food_out')
FOOD_JSON = os.path.abspath(_a[2]) if len(_a) > 2 else None
sys.argv = ['blender', '--', OUT_DIR, _a[1] if len(_a) > 1 else '100', 'none']
exec(open(os.path.join(HERE, 'igbo_places.py'), encoding='utf-8').read().split('# ── shared palette')[0])
random.seed(9)

# ── materials ────────────────────────────────────────────────────────────────
EARTH = noisy('MarketEarth', '#b98a5e', '#a77a50', scale=30, detail=4, rough=0.95)
RAFFIA = stripes('Raffia', ['#d6b56e', '#b8954f', '#c9a862', '#a8854a'], scale=9)
ZINC = noisy('Zinc', '#9aa3a8', '#7e878c', scale=6, detail=2, rough=0.5)
WOOD = noisy('StallWood', '#8a5a32', '#9c6a3c', scale=26, rough=0.6)
WOODD = noisy('StallWoodDark', '#5a3620', '#6a4226', scale=26, rough=0.6)
CLOTH = stripes('TableCloth', ['#1f5f99', '#e3b54a', '#c0392b', '#e3b54a'], scale=1.1)
UMB = stripes('Umbrella', ['#d62b2b', '#f4c430', '#2e8b57', '#f4c430'], scale=1.3)
TRAY = mat('EnamelTray', '#f1efe8', 0.35)
TRAYR = mat('EnamelRim', '#2b5aa8', 0.4)
BASK = stripes('Basket2', ['#d4a35a', '#a87635'], scale=18)
CORN = noisy('Corn', '#f2c94c', '#e0b23a', scale=60, detail=3, rough=0.6)
HUSK = mat('Husk', '#9cbf5a', 0.7)
PEPPER = mat('Pepper', '#d62020', 0.35)
PEPSTEM = mat('PepperStem', '#3f7a2a', 0.6)
PLANT = mat('Plantain', '#d9c03a', 0.55)
PLANTG = mat('PlantainGreen', '#8aa83a', 0.6)
PEAR = mat('Ube', '#4b2c6a', 0.3)
YAM = noisy('YamSkin2', '#8a6440', '#5e3f24', scale=40, detail=8, rough=1.0)
NOTE = mat('Naira', '#7fb17a', 0.7)
NOTE2 = mat('NairaDark', '#3f7a4a', 0.7)
LEAF = mat('Leaf2', '#4f8a3a', 0.7)

# ── the market (back layer) ──────────────────────────────────────────────────
W = 9.0
plane((0, 1.2, 0), W, 7, EARTH, name='Ground')
box((0, 3.2, 1.3), (W, 0.08, 2.6), RAFFIA, bevel=0, name='RaffiaScreen')            # the raffia screen behind the stall
for x in (-3.2, -1.1, 1.0, 3.1):
    cyl((x, 3.1, 1.3), 0.05, 2.6, WOODD, verts=8, name='ScreenPost')
box((-3.0, 2.9, 2.45), (3.0, 0.9, 0.05), ZINC, bevel=0, name='NeighbourRoof', rot=(math.radians(-8), 0, 0))   # a neighbour's zinc roof
box((-3.0, 2.75, 0.45), (2.4, 0.5, 0.9), WOODD, name='NeighbourTable')
for k in range(6):                                                                    # tomatoes in little heaps (back)
    ball((-3.9 + k * 0.35, 2.7, 0.95), (0.06, 0.06, 0.06), mat('Tomato', '#d83a2a', 0.4), name='Tomato')
# the big umbrella over our stall
UX, UY = -0.25, 1.55
cyl((UX, UY + 0.45, 1.25), 0.035, 2.5, WOODD, verts=8, name='UmbrellaPole')
cone((UX, UY, 2.45), 2.2, 0.05, 0.6, UMB, verts=16, name='Umbrella')
# the stall table (front layer): long table with a cloth front
TX0, TX1, TY, TH = -2.05, 1.45, 1.2, 0.72
table = [box(((TX0 + TX1) / 2, TY, TH), (TX1 - TX0, 0.7, 0.06), WOOD, name='StallTop'),
         box(((TX0 + TX1) / 2, TY - 0.34, TH / 2), (TX1 - TX0, 0.03, TH), CLOTH, bevel=0, name='StallCloth')]
for x in (TX0 + 0.06, TX1 - 0.06):
    table.append(box((x, TY - 0.3, TH / 2), (0.07, 0.07, TH), WOODD, bevel=0.005, name='StallLeg'))
# a plantain plant at the right edge
for (x, y) in ((3.95, 2.2),):
    cyl((x, y, 0.6), 0.06, 1.2, mat('Stem2', '#6c8a3a', 0.8), verts=8, name='Stem')
    for a in range(5):
        th = a * 1.25
        box((x + 0.35 * math.cos(th), y + 0.35 * math.sin(th), 1.25), (0.75, 0.22, 0.02), LEAF, bevel=0, name='Leaf', rot=(0, math.radians(-25), th))

# ── props on the table (each its own layer) ──────────────────────────────────
Z = TH + 0.03
def tray(x, y, r=0.22):
    return [cyl((x, y, Z + 0.015), r, 0.03, TRAY, name='Tray'), cyl((x, y, Z + 0.03), r + 0.01, 0.012, TRAYR, name='TrayRim')]

ITEMS = {}
X = {'corn': -1.65, 'pepper': -0.95, 'plantain': -0.25, 'pear': 0.45, 'yam': 1.1}
IY = TY - 0.05
# corn: three cobs on a tray
o = tray(X['corn'], IY)
for k in range(3):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.05, location=(X['corn'] - 0.1 + k * 0.1, IY, Z + 0.08))
    c = bpy.context.object; c.scale = (0.9, 3.0, 0.9); c.rotation_euler = (0, 0, math.radians(-10 + k * 10)); link(c, CORN)
    o.append(c)
    o.append(box((X['corn'] - 0.1 + k * 0.1, IY + 0.16, Z + 0.07), (0.05, 0.08, 0.03), HUSK, bevel=0.01, name='Husk'))
ITEMS['corn'] = o
# pepper: a heap of red peppers in an enamel bowl
o = [cyl((X['pepper'], IY, Z + 0.05), 0.17, 0.1, TRAY, name='Bowl'), cyl((X['pepper'], IY, Z + 0.1), 0.175, 0.015, TRAYR, name='BowlRim')]
for k in range(9):
    a = k * 0.7; r = 0.04 + 0.05 * (k % 3)
    o.append(ball((X['pepper'] + r * math.cos(a), IY + r * math.sin(a), Z + 0.12 + 0.03 * (k % 2)), (0.045, 0.03, 0.03), PEPPER, name='Pepper'))
ITEMS['pepper'] = o
# plantain: a bunch of curved fingers
o = []
for k in range(5):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.045, location=(X['plantain'] - 0.12 + k * 0.06, IY, Z + 0.06 + 0.02 * (k % 2)))
    p = bpy.context.object; p.scale = (0.9, 4.0, 0.9); p.rotation_euler = (math.radians(12), 0, math.radians(-15 + k * 6))
    link(p, PLANT if k % 2 else PLANTG); [setattr(f, 'use_smooth', True) for f in p.data.polygons]; o.append(p)
o.append(box((X['plantain'], IY + 0.17, Z + 0.07), (0.12, 0.05, 0.05), mat('PlantainCrown', '#6b5a2a', 0.8), bevel=0.01, name='Crown'))
ITEMS['plantain'] = o
# ube: purple African pears in a small basket
o = [cyl((X['pear'], IY, Z + 0.06), 0.16, 0.12, BASK, name='PearBasket')]
for k in range(5):
    a = k * 1.25
    o.append(ball((X['pear'] + 0.07 * math.cos(a), IY + 0.07 * math.sin(a), Z + 0.15 + 0.02 * (k % 2)), (0.055, 0.04, 0.04), PEAR, name='Ube'))
ITEMS['pear'] = o
# yam: two tubers
o = []
for k in range(2):
    for j, (dx, r) in enumerate(((-0.16, 0.06), (-0.05, 0.075), (0.07, 0.08), (0.17, 0.065))):
        o.append(ball((X['yam'] + dx, IY - 0.08 + k * 0.16, Z + r * 0.9), (r * 1.25, r, r * 0.95), YAM, name='YamLump'))
ITEMS['yam'] = o
# money: a little fan of naira notes, held by the customer (placed on the table edge; the app moves it to their hand)
MX, MY = 1.35, TY - 0.25
ITEMS['money'] = [box((MX + k * 0.03, MY, Z + 0.01 + k * 0.004), (0.16, 0.08, 0.004), NOTE if k % 2 else NOTE2, bevel=0, name='Note', rot=(0, 0, math.radians(-12 + k * 12)))
                  for k in range(3)]

S = 1.45                                                                  # make the food read at phone size
for k, objs in ITEMS.items():
    cx = X.get(k, MX); cy = IY if k in X else MY
    for ob in objs:
        ob.scale = tuple(v * S for v in ob.scale)
        ob.location.x = cx + (ob.location.x - cx) * S; ob.location.y = cy + (ob.location.y - cy) * S
        ob.location.z = Z + (ob.location.z - Z) * S

# ── light + camera ───────────────────────────────────────────────────────────
daylight(2.6, '#bcd6ee', 0.8)
ld = bpy.data.lights.new('Fill', 'AREA'); ld.energy = 300; ld.size = 6; ld.color = (1.0, 0.94, 0.85)
lo = bpy.data.objects.new('Fill', ld); scene.collection.objects.link(lo); lo.location = (0, -3.0, 2.8)
lo.rotation_euler = (Vector((0, 1.4, 0.8)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
cam = camera((0.0, -3.4, 2.75), (0.0, 1.5, 0.75), 30)
setup_render(960, 600, 64)

# ── layout data for the app ──────────────────────────────────────────────────
KID = 1.45
def feet(x, y):
    return figure_at(cam, x, y, KID)

BEHIND = TY + 0.55                                                     # where you stand behind the table
out = {
    'w': 960, 'h': 600,
    'npc': figure_at(cam, 2.45, 0.75, 1.72),                           # the customer, in front of the stall's right end
    'stand': {
        'start': feet(-0.6, BEHIND),
        'host': feet(1.85, 1.15),                                      # at the table's end, facing the customer
        **{k: feet(x, BEHIND) for k, x in X.items()},
    },
    'spots': {k: boxpct(cam, cuboid(x - 0.33, x + 0.33, IY - 0.28, IY + 0.28, Z, Z + 0.32)) for k, x in X.items()},
    'props': {k: boxpct(cam, cuboid(x - 0.29, x + 0.29, IY, IY, Z, Z + 0.26)) for k, x in X.items()},
    'depth': {**{k: pt(cam, (x, IY, 0))[1] for k, x in X.items()}, 'table': pt(cam, (0, TY - 0.36, 0))[1]},
    'seatDrop': 0.3,
}
out['props']['money'] = boxpct(cam, cuboid(MX - 0.1, MX + 0.14, MY, MY, Z, Z + 0.03))
out['depth']['money'] = pt(cam, (MX, MY, 0))[1]

# ── render the layers ────────────────────────────────────────────────────────
ALL = {'table': table, **ITEMS}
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
render('food', [], False)
for k in ALL:
    render('food_' + k, ALL[k], True)
if FOOD_JSON:
    os.makedirs(os.path.dirname(FOOD_JSON), exist_ok=True)
    json.dump(out, open(FOOD_JSON, 'w'), indent=1)
print(json.dumps(out)[:600])
print('done food')
