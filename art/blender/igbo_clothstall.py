# The cloth-stall act-scene (Igbo stage 5 "Ahịa Nkwọ", 12/09). A stall at the big Nkwọ market selling cloth and
# clothes: the learner's OWN character helps the trader. A customer asks "Nye m okpu" and the character hands it over,
# or takes their money. Same layout and camera as the food stall (igbo_foodstall.py), new goods:
#   cloth.webp          the market: raffia screen, a neighbour's stall, the big umbrella, hanging wrappers, the ground
#   cloth_table.webp    the stall table (transparent): drawn IN FRONT of your character
#   cloth_akwa / _uwe / _okpu / _shoes / _ichafu / _bag / _money .webp   props (transparent)
# + src/features/lessons/art/act_cloth.json
#
#   blender -b -P art/blender/igbo_clothstall.py -- <out_dir> <percent> <json_path>
import sys, os, math, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT_DIR = os.path.abspath(_a[0] if _a else 'cloth_out')
CJSON = os.path.abspath(_a[2]) if len(_a) > 2 else None
sys.argv = ['blender', '--', OUT_DIR, _a[1] if len(_a) > 1 else '100', 'none']
exec(open(os.path.join(HERE, 'igbo_places.py'), encoding='utf-8').read().split('# ── shared palette')[0])
random.seed(51)

# ── materials ────────────────────────────────────────────────────────────────
EARTH = noisy('MarketEarth', '#b98a5e', '#a77a50', scale=30, detail=4, rough=0.95)
RAFFIA = stripes('Raffia', ['#d6b56e', '#b8954f', '#c9a862', '#a8854a'], scale=9)
ZINC = noisy('Zinc', '#9aa3a8', '#7e878c', scale=6, detail=2, rough=0.5)
WOOD = noisy('StallWood', '#8a5a32', '#9c6a3c', scale=26, rough=0.6)
WOODD = noisy('StallWoodDark', '#5a3620', '#6a4226', scale=26, rough=0.6)
CLOTH = stripes('TableCloth', ['#7a2a8a', '#f0c040', '#2a8a5a', '#f0c040'], scale=1.1)
UMB = stripes('Umbrella', ['#2b6cd6', '#f4f4f0', '#2b6cd6', '#f4c430'], scale=1.3)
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
WAX1 = noisy('WaxA', '#d8401f', '#f2b020', scale=40, detail=2, rough=0.8)       # ankara wax prints (bold, blotchy)
WAX2 = noisy('WaxB', '#1f8a4a', '#f0d040', scale=40, detail=2, rough=0.8)
WAX3 = noisy('WaxC', '#5a2a9a', '#20b0a0', scale=40, detail=2, rough=0.8)
SHIRT = mat('Shirt', '#f3efe4', 0.7)
SHIRTB = mat('ShirtTrim', '#c9a030', 0.5)
CAP = mat('RedCap', '#b8231f', 0.8)
LEATHER = mat('Leather', '#6a3a1e', 0.6)
STRAP = mat('Strap', '#c08040', 0.6)
GELE = stripes('Gele', ['#e8b020', '#d8901a'], scale=30)
BAG = mat('BagRaffia', '#c9a060', 0.85)
BAGT = mat('BagTrim', '#7a3a1a', 0.6)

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
# wrappers hanging on a line along the raffia screen (decor)
for k, m_ in enumerate([WAX1, WAX2, WAX3, WAX1, WAX3, WAX2]):
    box((-2.6 + k * 1.05, 3.1, 1.25), (0.8, 0.02, 1.3), m_, bevel=0, name='HangingWrapper')
box((0, 3.08, 1.92), (6.6, 0.02, 0.02), mat('Line', '#5a4630', 0.8), bevel=0, name='Line')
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

# ── goods on the table (each its own layer) ───────────────────────────────────
Z = TH + 0.03
ITEMS = {}
X = {'akwa': -1.7, 'uwe': -1.05, 'okpu': -0.4, 'shoes': 0.2, 'ichafu': 0.75, 'bag': 1.2}
IY = TY - 0.05
# akwa: a stack of folded wax-print wrappers
ITEMS['akwa'] = [box((X['akwa'], IY, Z + 0.025 + k * 0.05), (0.42 - k * 0.02, 0.3, 0.045), m_, bevel=0.01, name='Wrapper')
                 for k, m_ in enumerate([WAX2, WAX1, WAX3])]
# uwe: a folded white shirt with gold trim
o = [box((X['uwe'], IY, Z + 0.03), (0.4, 0.32, 0.05), SHIRT, bevel=0.015, name='ShirtBody')]
o.append(box((X['uwe'], IY + 0.12, Z + 0.06), (0.16, 0.06, 0.03), SHIRTB, bevel=0.01, name='Collar'))
o.append(box((X['uwe'], IY - 0.02, Z + 0.058), (0.03, 0.24, 0.008), SHIRTB, bevel=0, name='Placket'))
ITEMS['uwe'] = o
# okpu: a red cap (a dome on a short band)
o = [cyl((X['okpu'], IY, Z + 0.05), 0.15, 0.1, CAP, verts=24, name='CapBand')]
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.15, location=(X['okpu'], IY, Z + 0.1))
d = bpy.context.object; d.scale = (1, 1, 0.6); link(d, CAP); [setattr(f, 'use_smooth', True) for f in d.data.polygons]; o.append(d)
ITEMS['okpu'] = o
# akpụkpọ ụkwụ: a pair of leather sandals
o = []
for dx in (-0.08, 0.08):
    o.append(box((X['shoes'] + dx, IY, Z + 0.015), (0.12, 0.3, 0.03), LEATHER, bevel=0.012, name='Sole'))
    o.append(box((X['shoes'] + dx, IY + 0.03, Z + 0.045), (0.13, 0.05, 0.03), STRAP, bevel=0.01, name='Strap'))
ITEMS['shoes'] = o
# ịchafụ: a folded gold head-tie (gele)
o = [box((X['ichafu'], IY, Z + 0.03), (0.3, 0.3, 0.05), GELE, bevel=0.02, name='GeleFold', rot=(0, 0, math.radians(45)))]
o.append(box((X['ichafu'], IY, Z + 0.07), (0.22, 0.22, 0.04), GELE, bevel=0.02, name='GeleFold2', rot=(0, 0, math.radians(20))))
ITEMS['ichafu'] = o
# akpa: a raffia handbag with a handle
o = [box((X['bag'], IY, Z + 0.1), (0.3, 0.12, 0.2), BAG, bevel=0.02, name='Bag'), box((X['bag'], IY - 0.061, Z + 0.15), (0.3, 0.004, 0.04), BAGT, bevel=0, name='BagBand')]
bpy.ops.mesh.primitive_torus_add(major_radius=0.09, minor_radius=0.012, location=(X['bag'], IY, Z + 0.22), rotation=(math.radians(90), 0, 0))
h = bpy.context.object; link(h, BAGT); o.append(h)
ITEMS['bag'] = o
# money: the customer's naira notes (the app moves them to their hand)
MX, MY = 1.35, TY - 0.25
ITEMS['money'] = [box((MX + k * 0.03, MY, Z + 0.01 + k * 0.004), (0.16, 0.08, 0.004), NOTE if k % 2 else NOTE2, bevel=0,
                      name='Note', rot=(0, 0, math.radians(-12 + k * 12))) for k in range(3)]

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
render('cloth', [], False)
for k in ALL:
    render('cloth_' + k, ALL[k], True)
if CJSON:
    os.makedirs(os.path.dirname(CJSON), exist_ok=True)
    json.dump(out, open(CJSON, 'w'), indent=1)
print(json.dumps(out)[:600])
print('done cloth')
