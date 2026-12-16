# The kitchen act-scene (user 12/08: "ok now add the kitchen act scene"). Nne's usekwu: an open-sided kitchen hut
# behind the house where the learner's OWN character helps cook: "Weta nkụ" (bring the firewood), "Weta nnu"
# (bring the salt), then "Were nri" (take the food) and sit down to eat. Layers with one camera, like igbo_obi.py:
#   kitchen.webp          the kitchen: smoky mud wall, thatch roof edge, the three-stone hearth with the soup pot,
#                         the wall shelf, the plate rack, your stool
#   kitchen_table.webp    the low table with the mortar in front of your stool (transparent, drawn IN FRONT of you)
#   kitchen_wood / _salt / _pepper / _cup / _plate / _food .webp   props (transparent), moved by the app
# + src/features/lessons/art/act_kitchen.json: tap boxes, where your character stands, the cook's spot, draw depths.
#
#   blender -b -P art/blender/igbo_kitchen.py -- <out_dir> <percent> <json_path>
import sys, os, math, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT_DIR = os.path.abspath(_a[0] if _a else 'kitchen_out')
KJSON = os.path.abspath(_a[2]) if len(_a) > 2 else None
sys.argv = ['blender', '--', OUT_DIR, _a[1] if len(_a) > 1 else '100', 'none']
exec(open(os.path.join(HERE, 'igbo_places.py'), encoding='utf-8').read().split('# ── shared palette')[0])
random.seed(13)

# ── materials ────────────────────────────────────────────────────────────────
EARTH = noisy('KitchenFloor', '#a8774c', '#946640', scale=30, detail=4, rough=0.95)
MUD = noisy('KitchenMud', '#b8683a', '#a65a30', scale=9, detail=3, rough=0.95)
SOOT = noisy('Soot', '#4a3326', '#3a281e', scale=7, detail=3, rough=1.0)
THATCH = noisy('KThatch', '#c9a35a', '#a8823f', scale=60, detail=6, rough=1.0)
THATCHD = noisy('KThatchDark', '#8f6b30', '#7a5826', scale=60, detail=6, rough=1.0)
WOOD = noisy('KWood', '#7a4a26', '#8c5a30', scale=26, rough=0.55)
WOODD = noisy('KWoodDark', '#4e2e18', '#5c3820', scale=26, rough=0.6)
STONE = noisy('HearthStone', '#7d7366', '#665d52', scale=12, detail=4, rough=0.9)
FIRE = mat('Fire', '#ff8a2a', 0.6)
FIREY = mat('FireCore', '#ffd04a', 0.6)
POT = noisy('PotIron', '#2b2724', '#3a342f', scale=20, rough=0.55)
SOUP = mat('OfeOnugbu', '#3f5a1e', 0.3)
CLAY = noisy('KClay', '#9a4e2c', '#874226', scale=14, rough=0.75)
CALAB = noisy('KCalabash', '#d9b45e', '#c9a24c', scale=10, rough=0.6)
ENAMEL = mat('Enamel', '#f1efe8', 0.35)
ENAMELR = mat('EnamelBlue', '#2b5aa8', 0.4)
SALT = mat('Salt', '#f6f4ee', 0.8)
PEPPER = mat('KPepper', '#d62020', 0.35)
FUFU = mat('Fufu', '#f2ead6', 0.7)
BASK = stripes('KBasket', ['#d4a35a', '#a87635'], scale=18)
LEAF = mat('KLeaf', '#4f8a3a', 0.7)

# ── the kitchen (back layer) ─────────────────────────────────────────────────
W = 9.0
plane((0, 1.2, 0), W, 7, EARTH, name='Floor')
box((0, 3.1, 1.15), (W, 0.25, 2.3), MUD, bevel=0, name='KitchenWall')
# dried corn cobs hanging in a bunch (right) and a hanging calabash + basket (left of the fire)
for k in range(5):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.05, location=(2.35 + (k - 2) * 0.07, 2.92, 1.45 - abs(k - 2) * 0.05))
    cb = bpy.context.object; cb.scale = (0.9, 0.9, 3.2); link(cb, mat('DryCorn', '#e8b23a', 0.7))
box((2.35, 2.93, 1.68), (0.3, 0.03, 0.06), mat('Rope', '#8a6a3a', 0.9), bevel=0, name='Rope')
cyl((-0.2, 2.9, 1.45), 0.16, 0.22, BASK, name='HangingBasket')
box((-0.2, 2.93, 1.7), (0.02, 0.02, 0.3), mat('Rope2', '#8a6a3a', 0.9), bevel=0, name='Rope')
eave = box((0, 2.3, 2.5), (W, 1.9, 0.18), THATCH, bevel=0.02, name='Roof', rot=(math.radians(-16), 0, 0))
box((0, 1.42, 2.21), (W, 0.12, 0.22), THATCHD, bevel=0.02, name='RoofFringe')
for x in (-3.6, 3.6):
    cyl((x, 1.5, 1.1), 0.08, 2.2, WOODD, verts=10, name='Post')
# the three-stone hearth (ekwu) with the soup pot on the fire
HX, HY = 0.95, 2.3
for k in range(3):
    a = math.radians(90 + k * 120)
    ball((HX + 0.3 * math.cos(a), HY + 0.3 * math.sin(a), 0.12), (0.17, 0.15, 0.14), STONE, name='HearthStone')
for k in range(5):                                                                     # glowing fire + burning sticks
    a = k * 1.3
    st = cyl((HX + 0.32 * math.cos(a), HY + 0.32 * math.sin(a), 0.05), 0.03, 0.5, WOODD, verts=8, name='FireStick')
    st.rotation_euler = (0, math.radians(90), a)
ball((HX, HY, 0.1), (0.16, 0.16, 0.1), FIRE, name='Fire')
ball((HX, HY, 0.12), (0.08, 0.08, 0.08), FIREY, name='FireCore')
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.34, location=(HX, HY, 0.5))
pot = bpy.context.object; pot.scale = (1, 1, 0.8); link(pot, POT); [setattr(p, 'use_smooth', True) for p in pot.data.polygons]
cyl((HX, HY, 0.74), 0.27, 0.03, SOUP, name='Soup')
cyl((HX, HY, 0.75), 0.29, 0.02, POT, name='PotRim')
box((HX + 0.12, HY - 0.05, 0.92), (0.03, 0.03, 0.5), WOOD, bevel=0, name='Spoon', rot=(0, math.radians(25), 0))
# the wall shelf (left) where the salt and pepper live
SHX0, SHX1, SHY, SHZ = -2.75, -1.2, 2.88, 1.0
box(((SHX0 + SHX1) / 2, SHY, SHZ), (SHX1 - SHX0, 0.36, 0.05), WOOD, name='Shelf')
for x in (SHX0 + 0.1, SHX1 - 0.1):
    box((x, SHY + 0.1, SHZ - 0.18), (0.05, 0.12, 0.3), WOODD, bevel=0, name='ShelfBracket')
cyl((-2.55, SHY, SHZ + 0.1), 0.09, 0.18, CLAY, name='ShelfJar')                     # a jar that stays
# the udu water pot (left front of the shelf) with a stool for the cup
PX, PY = -3.0, 2.25
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.3, location=(PX, PY, 0.34))
udu = bpy.context.object; link(udu, CLAY); [setattr(p, 'use_smooth', True) for p in udu.data.polygons]
cyl((PX, PY, 0.68), 0.12, 0.12, CLAY, name='UduNeck')
CSX, CSY = PX + 0.5, PY - 0.3
cyl((CSX, CSY, 0.2), 0.15, 0.4, WOOD, verts=20, name='CupStool')
# the plate rack (right, past the cook)
RX, RY = 3.0, 2.55
box((RX, RY, 0.4), (0.8, 0.4, 0.06), WOOD, name='RackTop')
for dx in (-0.35, 0.35):
    for dy in (-0.15, 0.15):
        box((RX + dx, RY + dy, 0.2), (0.05, 0.05, 0.4), WOODD, bevel=0, name='RackLeg')
# a small stool by the hearth where the dished-up food waits
FX, FY = 0.05, 2.25
cyl((FX, FY, 0.17), 0.17, 0.34, WOOD, verts=20, name='FoodStool')
# YOUR stool (front left) + the low table with the mortar in front of it (front layer)
SX, SY = -1.25, 0.95
cyl((SX, SY, 0.18), 0.2, 0.36, WOOD, verts=20, name='MyStool')
cyl((SX, SY, 0.37), 0.24, 0.04, WOOD, verts=24, name='MyStoolTop')
TBX, TBY, TBH = SX, SY - 0.42, 0.45
table = [box((TBX, TBY, TBH), (0.95, 0.42, 0.05), WOOD, name='TableTop'),
         box((TBX, TBY - 0.19, TBH / 2), (0.95, 0.04, TBH), WOODD, bevel=0.004, name='TableFront')]
table.append(cyl((TBX + 0.25, TBY, TBH + 0.16), 0.12, 0.28, WOOD, verts=16, name='Mortar'))          # ikwe (mortar)
table.append(cyl((TBX + 0.25, TBY, TBH + 0.31), 0.1, 0.02, WOODD, verts=16, name='MortarHole'))
p = cyl((TBX + 0.32, TBY, TBH + 0.45), 0.025, 0.55, WOODD, verts=8, name='Pestle'); p.rotation_euler = (0, math.radians(18), 0)
table.append(p)
table.append(cyl((TBX - 0.22, TBY, TBH + 0.04), 0.13, 0.04, CALAB, name='Calabash'))
# a plantain plant at the left edge
for (x, y) in ((-3.95, 1.6),):
    cyl((x, y, 0.6), 0.06, 1.2, mat('KStem', '#6c8a3a', 0.8), verts=8, name='Stem')
    for a in range(5):
        th = a * 1.25
        box((x + 0.35 * math.cos(th), y + 0.35 * math.sin(th), 1.25), (0.75, 0.22, 0.02), LEAF, bevel=0, name='Leaf', rot=(0, math.radians(-25), th))

# ── props (each its own layer) ───────────────────────────────────────────────
# firewood (nkụ): a bundle of sticks on the floor by the wall
WX, WY = -0.55, 2.45
wood = []
for k in range(6):
    wood.append(cyl((WX - 0.1 + (k % 3) * 0.1, WY, 0.06 + (k // 3) * 0.1), 0.05, 0.75, WOODD if k % 2 else WOOD, verts=8, name='Stick'))
    wood[-1].rotation_euler = (0, math.radians(90), math.radians(-8 + k * 3))
# salt (nnu): a white heap in an enamel bowl on the shelf
SAX = -2.05
salt = [cyl((SAX, SHY, SHZ + 0.07), 0.13, 0.1, ENAMEL, name='SaltBowl'), cyl((SAX, SHY, SHZ + 0.12), 0.135, 0.012, ENAMELR, name='SaltRim')]
salt.append(ball((SAX, SHY, SHZ + 0.14), (0.11, 0.11, 0.05), SALT, name='SaltHeap'))
# pepper (ose): red peppers in a small basket on the shelf
PEX = -1.5
pepper = [cyl((PEX, SHY, SHZ + 0.07), 0.13, 0.11, BASK, name='PepperBasket')]
for k in range(6):
    a = k * 1.05
    pepper.append(ball((PEX + 0.06 * math.cos(a), SHY + 0.06 * math.sin(a), SHZ + 0.15 + 0.02 * (k % 2)), (0.045, 0.03, 0.03), PEPPER, name='Pepper'))
# the calabash cup of water on its stool
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.11, location=(CSX, CSY, 0.46))
c = bpy.context.object; c.scale = (1.3, 1.3, 0.85); link(c, CALAB); [setattr(q, 'use_smooth', True) for q in c.data.polygons]
cup = [c, cyl((CSX, CSY, 0.515), 0.085, 0.01, mat('KWater', '#5f9fd0', 0.2), name='CupWater')]
# plates (efere): a stack of enamel plates on the rack
plate = []
for k in range(4):
    plate.append(cyl((RX, RY, 0.45 + k * 0.03), 0.2, 0.022, ENAMEL, name='Plate'))
    plate.append(cyl((RX, RY, 0.462 + k * 0.03), 0.205, 0.006, ENAMELR, name='PlateRim'))
# the food (nri): fufu and a bowl of ofe on an enamel tray, waiting on the stool by the fire
food = [cyl((FX, FY, 0.36), 0.22, 0.025, ENAMEL, name='FoodTray'), cyl((FX, FY, 0.372), 0.225, 0.006, ENAMELR, name='FoodTrayRim')]
food.append(ball((FX - 0.08, FY, 0.43), (0.08, 0.08, 0.06), FUFU, name='Fufu'))
food.append(cyl((FX + 0.09, FY, 0.41), 0.08, 0.07, ENAMEL, name='SoupBowl'))
food.append(cyl((FX + 0.09, FY, 0.445), 0.07, 0.01, SOUP, name='BowlSoup'))

# ── light + camera ───────────────────────────────────────────────────────────
daylight(2.3, '#bcd6ee', 0.7)
ld = bpy.data.lights.new('Fill', 'AREA'); ld.energy = 260; ld.size = 6; ld.color = (1.0, 0.94, 0.85)
lo = bpy.data.objects.new('Fill', ld); scene.collection.objects.link(lo); lo.location = (0, -3.0, 2.8)
lo.rotation_euler = (Vector((0, 1.6, 0.6)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
fl = bpy.data.lights.new('FireGlow', 'POINT'); fl.energy = 60; fl.color = (1.0, 0.55, 0.2); fl.shadow_soft_size = 0.3
fo = bpy.data.objects.new('FireGlow', fl); scene.collection.objects.link(fo); fo.location = (HX, HY - 0.2, 0.3)
cam = camera((0.0, -3.7, 1.8), (0.0, 1.6, 1.0), 30)
setup_render(960, 600, 64)

# ── layout data for the app ──────────────────────────────────────────────────
KID = 1.45
def feet(x, y):
    return figure_at(cam, x, y, KID)
def place(x, y, z):                                            # where a put-away thing lands (bottom centre, % of frame)
    p = pt(cam, (x, y, z)); return {'x': p[0], 'y': p[1], 'depth': pt(cam, (x, y, 0))[1]}

out = {
    'w': 960, 'h': 600,
    'npc': figure_at(cam, 1.9, 1.95, 1.72),                            # the cook, right of the hearth
    'stand': {
        'seat': feet(SX + 0.02, SY + 0.02),
        'start': feet(-2.25, 0.85),
        'host': feet(1.15, 1.45),                                      # in front of the cook
        'wood': feet(WX + 0.1, WY - 0.6),
        'salt': feet(SAX, SHY - 0.7),
        'pepper': feet(PEX, SHY - 0.7),
        'cup': feet(CSX + 0.45, CSY - 0.4),
        'plate': feet(RX - 0.55, RY - 0.55),
        'food': feet(FX - 0.05, FY - 0.6),
        'pot': feet(HX - 0.72, HY - 0.3),                              # put mode (12/09): in the soup, in the fire, on the table
        'fire': feet(HX - 0.75, HY - 0.45),
        'table': feet(TBX + 0.15, TBY + 0.45),
    },
    'places': {'pot': place(HX - 0.05, HY - 0.05, 0.66), 'fire': place(HX - 0.05, HY - 0.42, 0.0), 'table': place(TBX - 0.2, TBY + 0.05, TBH + 0.03)},
    'spots': {
        'stool': boxpct(cam, cuboid(SX - 0.3, SX + 0.3, SY - 0.1, SY + 0.3, 0.0, 0.42)),
        'wood': boxpct(cam, cuboid(WX - 0.45, WX + 0.45, WY - 0.25, WY + 0.15, 0.0, 0.3)),
        'salt': boxpct(cam, cuboid(SAX - 0.24, SAX + 0.24, SHY - 0.15, SHY + 0.15, SHZ - 0.05, SHZ + 0.3)),
        'pepper': boxpct(cam, cuboid(PEX - 0.24, PEX + 0.24, SHY - 0.15, SHY + 0.15, SHZ - 0.05, SHZ + 0.3)),
        'cup': boxpct(cam, cuboid(PX - 0.35, CSX + 0.2, PY - 0.45, PY + 0.3, 0.0, 0.8)),
        'plate': boxpct(cam, cuboid(RX - 0.42, RX + 0.42, RY - 0.25, RY + 0.25, 0.0, 0.62)),
        'food': boxpct(cam, cuboid(FX - 0.28, FX + 0.28, FY - 0.25, FY + 0.25, 0.0, 0.5)),
        'pot': boxpct(cam, cuboid(HX - 0.36, HX + 0.36, HY - 0.3, HY + 0.3, 0.36, 0.85)),       # put mode drop places
        'fire': boxpct(cam, cuboid(HX - 0.5, HX + 0.5, HY - 0.45, HY - 0.2, 0.0, 0.3)),
        'table': boxpct(cam, cuboid(TBX - 0.5, TBX + 0.5, TBY - 0.2, TBY + 0.2, TBH - 0.1, TBH + 0.35)),
    },
    'props': {k: boxpct(cam, v) for k, v in {
        'wood': cuboid(WX - 0.42, WX + 0.42, WY, WY, 0.0, 0.22),
        'salt': cuboid(SAX - 0.14, SAX + 0.14, SHY, SHY, SHZ + 0.02, SHZ + 0.19),
        'pepper': cuboid(PEX - 0.14, PEX + 0.14, SHY, SHY, SHZ + 0.02, SHZ + 0.19),
        'cup': cuboid(CSX - 0.14, CSX + 0.14, CSY, CSY, 0.4, 0.53),
        'plate': cuboid(RX - 0.2, RX + 0.2, RY, RY, 0.43, 0.56),
        'food': cuboid(FX - 0.22, FX + 0.22, FY, FY, 0.34, 0.5),
    }.items()},
    'depth': {'wood': pt(cam, (WX, WY, 0))[1], 'salt': pt(cam, (SAX, SHY, 0))[1], 'pepper': pt(cam, (PEX, SHY, 0))[1],
              'cup': pt(cam, (CSX, CSY, 0))[1], 'plate': pt(cam, (RX, RY, 0))[1], 'food': pt(cam, (FX, FY, 0))[1],
              'table': pt(cam, (TBX, TBY - 0.2, 0))[1]},
    'seatDrop': 0.3,
}

# ── render the layers ────────────────────────────────────────────────────────
ALL = {'table': table, 'wood': wood, 'salt': salt, 'pepper': pepper, 'cup': cup, 'plate': plate, 'food': food}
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
render('kitchen', [], False)
for k in ALL:
    render('kitchen_' + k, ALL[k], True)
if KJSON:
    os.makedirs(os.path.dirname(KJSON), exist_ok=True)
    json.dump(out, open(KJSON, 'w'), indent=1)
print(json.dumps(out)[:600])
print('done kitchen')
