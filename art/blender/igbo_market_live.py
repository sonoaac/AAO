# Live market (user 12/09: "build another live room, the market run" + "research igbo dishes ... egusi, jollof rice ...
# how to cook it too"). Ahịa Nkwọ seen from above with the SAME orthographic camera as the live kitchen
# (igbo_kitchen_live.py), so the learner's character is the same size in both rooms. Three stalls along the back:
#   veg   (Adaeze)       ụgụ, onugbu, tomato, ose, yabasị
#   grain (Ugo)          osikapa, egwusi, ede, agwa (beans, decoration)
#   oil   (Ichie Nnamdi) mmanụ (palm oil), mmanụ ọpapa (groundnut oil), ayịya (crayfish), okporoko (stockfish),
#                        anụ (meat), anụ ọkụkọ (chicken)
# The learner walks the plaza, buys what Nne's recipe needs in Igbo, pays in ₦10 notes, then goes home down the path.
#
#   blender -b -P art/blender/igbo_market_live.py -- <out_dir> <percent> <json_path> [market|icons|<layer,...>]
#     market (default): market.webp + market_<stall>.webp (stall table + goods, drawn by depth) + the JSON
#     icons:            /food/<id>.webp, one transparent 3/4 picture per ingredient and per finished dish (carried
#                       in the hand in both rooms, and shown in the recipe book); give <out_dir> = public/world/igbo/food
import sys, os, math, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
M_OUT = os.path.abspath(_a[0] if _a else 'market_out')
M_PCT = _a[1] if len(_a) > 1 else '100'
M_JSON = os.path.abspath(_a[2]) if len(_a) > 2 and _a[2] != '-' else None
M_MODE = _a[3] if len(_a) > 3 else 'market'
sys.argv = ['blender', '--', M_OUT, M_PCT, 'none']
_pl = open(os.path.join(HERE, 'igbo_places.py'), encoding='utf-8').read()
exec(_pl.split('# ── shared palette')[0])
exec('# ── shared palette' + _pl.split('# ── shared palette')[1].split('\nout = {}')[0])   # palette + palm / tree / yams
random.seed(21)

# ── materials ────────────────────────────────────────────────────────────────
EARTH = noisy('MarketEarth', '#c49a63', '#b08550', scale=14, detail=4, rough=1.0)
PATH = noisy('MarketPath', '#d7b88a', '#c8a676', scale=18, detail=3, rough=1.0)
RAFFIA = stripes('Raffia', ['#d6b56e', '#b8954f', '#c9a862', '#a8854a'], scale=9)
ZINC = noisy('Zinc', '#9aa3a8', '#7e878c', scale=6, detail=2, rough=0.5)
RUSTZ = noisy('ZincRust', '#a0704c', '#8a5d3c', scale=5, detail=3, rough=0.7)
WOOD = noisy('StallWood', '#8a5a32', '#9c6a3c', scale=26, rough=0.6)
WOODD = noisy('StallWoodDark', '#5a3620', '#6a4226', scale=26, rough=0.6)
CLOTHS3 = [stripes('ClothV', ['#2e8b57', '#f4c430', '#2e8b57', '#c0392b'], scale=1.1),
           stripes('ClothG', ['#1f5f99', '#e3b54a', '#c0392b', '#e3b54a'], scale=1.1),
           stripes('ClothO', ['#8e2b1c', '#f1d27a', '#2b3a6b', '#f1d27a'], scale=1.1)]
TRAY = mat('EnamelTray', '#f1efe8', 0.35)
TRAYR = mat('EnamelRim', '#2b5aa8', 0.4)
BASIN = mat('Basin', '#c9ccd0', 0.3, metal=0.6)
BASK = stripes('Basket2', ['#d4a35a', '#a87635'], scale=18)
SACK = noisy('Sack', '#d9c9a0', '#c4b086', scale=40, detail=6, rough=1.0)
RICE = noisy('Rice', '#f6f3ea', '#e6e0d0', scale=90, detail=8, rough=0.8)
EGUSI = noisy('Egusi', '#efe2b8', '#e2d09c', scale=70, detail=8, rough=0.9)
BEANS = noisy('Beans', '#c9a27a', '#a77d55', scale=80, detail=6, rough=0.7)
UGU = mat('Ugu', '#2f7a2a', 0.6)
UGU2 = mat('Ugu2', '#3f9433', 0.6)
ONUGBU = mat('Onugbu', '#4d6b2a', 0.65)
ONUGBU2 = mat('Onugbu2', '#3d5a22', 0.65)
STEM = mat('LeafStem', '#7a9a3a', 0.7)
TOMATO = mat('Tomato', '#d83a2a', 0.35)
TOMSTEM = mat('TomatoStem', '#3f7a2a', 0.6)
PEPPER = mat('Pepper', '#d62020', 0.35)
PEPPERY = mat('PepperYellow', '#f0a020', 0.35)
ONION = mat('Onion', '#9a4a5a', 0.45)
ONIONT = mat('OnionTop', '#c9a37a', 0.6)
COCO = noisy('Cocoyam', '#6e4a30', '#4e321e', scale=40, detail=8, rough=1.0)
COCOI = mat('CocoyamInside', '#efe4d2', 0.7)
PALM = mat('PalmOil', '#c2280f', 0.15)
GNUT = mat('GroundnutOil', '#e8c04a', 0.12)
GLASS = mat('BottleGlass', '#e8e4da', 0.08)
CAP = mat('BottleCap', '#2a6a3a', 0.4)
JERRY = mat('Jerrycan', '#e8b020', 0.5)
CRAY = noisy('Crayfish', '#d8642a', '#b84a1c', scale=60, detail=6, rough=0.7)
STOCK = noisy('Stockfish', '#b9b2a2', '#948b78', scale=25, detail=6, rough=0.9)
MEAT = noisy('Meat', '#b0303a', '#8a2028', scale=18, detail=4, rough=0.45)
FAT = mat('MeatFat', '#efe0d0', 0.6)
CHICK = noisy('Chicken', '#f0d2a8', '#e2bc8c', scale=20, detail=3, rough=0.6)
NOTE = mat('Naira', '#7fb17a', 0.7)
PLATE = mat('PlateWhite', '#f6f4ef', 0.3)
FUFU = mat('Fufu', '#f4efe2', 0.75)
YAMCUT = mat('YamCut', '#f1e6c8', 0.7)
EGUSISOUP = noisy('EgusiSoup', '#e8b23a', '#d9962a', scale=30, detail=5, rough=0.4)
JOLLOF = noisy('Jollof', '#e0541e', '#c8461a', scale=110, detail=8, rough=0.6)
ONUSOUP = noisy('OnugbuSoup', '#6a4e1e', '#56401a', scale=20, detail=4, rough=0.35)
SAUCE = mat('PepperSauce', '#c8301c', 0.3)

def leaf_bunch(x, y, z, c1, c2, n=9, big=1.0):
    """A tied bunch of leaves lying on the table (ugu / bitter leaf)."""
    o = []
    for k in range(n):
        a = -0.6 + 1.2 * k / max(1, n - 1)
        L = 0.16 * big * (0.85 + 0.3 * random.random())
        cx, cy = x + 0.09 * math.sin(a) * big, y + 0.02 * k / n
        ob = ball((cx + L * 0.5 * math.sin(a), cy + L * 0.5 * math.cos(a), z + 0.02 + 0.012 * (k % 3)),
                  (0.055 * big, L, 0.012 * big), c1 if k % 2 else c2, name='Leaf')
        ob.rotation_euler = (math.radians(8), 0, -a)
        o.append(ob)
    o.append(box((x, y - 0.06 * big, z + 0.02), (0.05 * big, 0.12 * big, 0.03 * big), STEM, bevel=0.008, name='LeafTie'))
    return o

def heap(x, y, z, m, r, n, spread, squash=1.0, name='Heap', stem=None):
    o = []
    for k in range(n):
        a = k * 2.4; rr = spread * math.sqrt(k / max(1, n))
        lay = 0 if k < n * 0.65 else 1
        o.append(ball((x + rr * math.cos(a), y + rr * math.sin(a), z + r * squash + lay * r * 1.4), (r, r, r * squash), m, name=name))
        if stem is not None:
            o.append(ball((x + rr * math.cos(a), y + rr * math.sin(a), z + r * squash * 2 + lay * r * 1.4), (r * 0.3, r * 0.3, r * 0.12), stem, name=name + 'Stem'))
    return o

def bowl(x, y, z, r=0.17, h=0.1, m=TRAY, rim=TRAYR):
    return [cyl((x, y, z + h / 2), r, h, m, name='Bowl'), cyl((x, y, z + h), r + 0.006, 0.014, rim, name='BowlRim')]

# ── every good, built at (x, y) on a surface at height z ─────────────────────
def g_ugu(x, y, z):        return leaf_bunch(x, y, z, UGU, UGU2, 10, 1.25)
def g_onugbu(x, y, z):     return leaf_bunch(x, y, z, ONUGBU, ONUGBU2, 9, 1.05)
def g_tomato(x, y, z):     return bowl(x, y, z, 0.16, 0.06) + heap(x, y, z + 0.06, TOMATO, 0.05, 9, 0.1, 0.85, 'Tomato', TOMSTEM)
def g_ose(x, y, z):
    o = bowl(x, y, z, 0.13, 0.06)
    for k in range(10):
        a = k * 2.4; rr = 0.08 * math.sqrt(k / 10)
        p = ball((x + rr * math.cos(a), y + rr * math.sin(a), z + 0.09 + 0.02 * (k % 2)), (0.035, 0.03, 0.026), PEPPER if k % 3 else PEPPERY, name='Ose')
        p.rotation_euler.z = a; o.append(p)
    return o
def g_yabasi(x, y, z):     return heap(x, y, z, ONION, 0.052, 7, 0.1, 0.9, 'Onion', ONIONT)
def g_osikapa(x, y, z):
    o = [cyl((x, y, z + 0.16), 0.17, 0.32, SACK, verts=20, name='Sack'),
         cyl((x, y, z + 0.33), 0.175, 0.05, SACK, verts=20, name='SackLip'),
         ball((x, y, z + 0.33), (0.16, 0.16, 0.05), RICE, name='RiceTop')]
    return o
def g_egwusi(x, y, z):     return bowl(x, y, z, 0.17, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.155, 0.155, 0.06), EGUSI, name='EgusiTop')]
def g_ede(x, y, z):
    o = bowl(x, y, z, 0.16, 0.06, BASK, BASK)
    for k in range(6):
        a = k * 1.05; rr = 0.075 if k else 0
        c = ball((x + rr * math.cos(a), y + rr * math.sin(a), z + 0.1 + (0.04 if not k else 0)), (0.05, 0.045, 0.06), COCO, name='Cocoyam')
        c.rotation_euler = (0.4, 0.3 * k, a); o.append(c)
    return o
def g_agwa(x, y, z):       return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.14, 0.14, 0.05), BEANS, name='BeansTop')]
def bottle(x, y, z, m, cap=CAP, h=0.26):
    return [cyl((x, y, z + h * 0.38), 0.055, h * 0.76, m, verts=16, name='BottleBody'),
            cone((x, y, z + h * 0.86), 0.055, 0.02, h * 0.2, m, verts=16, name='BottleNeck'),
            cyl((x, y, z + h * 0.98), 0.022, 0.03, cap, verts=12, name='BottleCap')]
def g_mmanu(x, y, z):      return bottle(x - 0.07, y, z, PALM) + bottle(x + 0.07, y + 0.03, z, PALM)
def g_mmanu_opapa(x, y, z): return bottle(x - 0.07, y, z, GNUT, mat('CapR', '#b02a2a', 0.4)) + bottle(x + 0.07, y + 0.03, z, GNUT, mat('CapR', '#b02a2a', 0.4))
def g_ayiya(x, y, z):
    o = bowl(x, y, z, 0.15, 0.06)
    for k in range(14):
        a = k * 2.4; rr = 0.1 * math.sqrt(k / 14)
        c = ball((x + rr * math.cos(a), y + rr * math.sin(a), z + 0.08 + 0.012 * (k % 3)), (0.034, 0.012, 0.012), CRAY, name='Cray')
        c.rotation_euler = (0, 0.3, a); o.append(c)
    return o
def g_okporoko(x, y, z):
    o = []
    for k in range(3):
        s = ball((x - 0.05 + k * 0.05, y, z + 0.03 + k * 0.02), (0.03, 0.2, 0.025), STOCK, name='Stockfish')
        s.rotation_euler = (0.05, 0.1, math.radians(-25 + k * 25)); o.append(s)
        o.append(cone((x - 0.05 + k * 0.05 + 0.09 * math.sin(math.radians(25 - k * 25)), y + 0.2 * math.cos(math.radians(25 - k * 25)), z + 0.03 + k * 0.02),
                      0.04, 0.0, 0.06, STOCK, verts=8, rot=(math.radians(-90), 0, math.radians(-25 + k * 25)), name='StockTail'))
    return o
def g_anu(x, y, z):
    o = [cyl((x, y, z + 0.01), 0.18, 0.02, TRAY, name='MeatTray')]
    for k in range(5):
        a = k * 1.3; rr = 0.08 if k else 0
        m_ = box((x + rr * math.cos(a), y + rr * math.sin(a), z + 0.05 + (0.03 if not k else 0)), (0.09, 0.07, 0.05), MEAT, bevel=0.02, name='Meat')
        m_.rotation_euler.z = a; o.append(m_)
        o.append(box((x + rr * math.cos(a) + 0.03, y + rr * math.sin(a), z + 0.08 + (0.03 if not k else 0)), (0.03, 0.07, 0.012), FAT, bevel=0.005, name='Fat'))
    return o
def g_okuko(x, y, z):
    o = [cyl((x, y, z + 0.01), 0.18, 0.02, TRAY, name='ChickTray'),
         ball((x, y, z + 0.09), (0.12, 0.15, 0.08), CHICK, name='ChickBody')]
    for s in (-1, 1):
        o.append(ball((x + 0.09 * s, y - 0.12, z + 0.07), (0.04, 0.08, 0.04), CHICK, name='ChickLeg'))
    return o
def g_ji(x, y, z):
    return [ball((x + dx, y + dy, z + r * 0.9), (r * 1.3, r, r * 0.95), noisy('YamSkin2', '#8a6440', '#5e3f24', scale=40, detail=8, rough=1.0), name='YamLump')
            for (dx, dy, r) in ((-0.1, 0, 0.07), (0.02, 0.02, 0.085), (0.13, -0.01, 0.07))]
def g_nnu(x, y, z):        return bowl(x, y, z, 0.1, 0.06) + [ball((x, y, z + 0.06), (0.09, 0.09, 0.03), mat('Salt', '#f6f4ee', 0.8), name='SaltTop')]

# finished dishes (recipe book + carried to Nne)
def d_plate(x, y, z, r=0.2):
    return [cyl((x, y, z + 0.012), r, 0.024, PLATE, verts=32, name='Plate'), cyl((x, y, z + 0.026), r * 0.8, 0.004, mat('PlateIn', '#ecebe6', 0.3), verts=32, name='PlateIn')]
def d_soup(x, y, z, soup, bits=None):
    o = [cyl((x, y, z + 0.045), 0.12, 0.09, PLATE, verts=32, name='SoupBowl'), cyl((x, y, z + 0.088), 0.108, 0.006, soup, verts=32, name='SoupTop')]
    if bits:
        for k in range(8):
            a = k * 2.4; rr = 0.075 * math.sqrt((k + 1) / 8)
            o.append(ball((x + rr * math.cos(a), y + rr * math.sin(a), z + 0.093), (0.022, 0.02, 0.008), bits, name='SoupBit'))
    return o
def dish_egwusi(x, y, z):
    return d_plate(x + 0.08, y + 0.02, z, 0.16) + [ball((x + 0.1, y + 0.03, z + 0.08), (0.1, 0.1, 0.075), FUFU, name='Fufu')] + \
        d_soup(x - 0.12, y - 0.03, z, EGUSISOUP, UGU) + [ball((x - 0.14 + 0.05 * k, y - 0.05 + 0.03 * (k % 2), z + 0.1), (0.018, 0.018, 0.012), EGUSI, name='Clump') for k in range(3)]
def dish_jollof(x, y, z):
    return d_plate(x, y, z, 0.22) + [ball((x - 0.03, y + 0.02, z + 0.03), (0.15, 0.14, 0.055), JOLLOF, name='JollofRice'),
                                     ball((x + 0.12, y - 0.07, z + 0.07), (0.07, 0.05, 0.04), mat('ChickFried', '#a8561f', 0.45), name='ChickenPiece'),
                                     *[ball((x - 0.13 + 0.06 * k, y - 0.13, z + 0.045), (0.035, 0.025, 0.018), mat('Plantain', '#e8a030', 0.5), name='Dodo') for k in range(3)]]
def dish_onugbu(x, y, z):
    return d_plate(x + 0.08, y + 0.02, z, 0.16) + [ball((x + 0.1, y + 0.03, z + 0.08), (0.1, 0.1, 0.075), FUFU, name='Fufu')] + \
        d_soup(x - 0.12, y - 0.03, z, ONUSOUP, ONUGBU)
def dish_ji(x, y, z):
    o = d_plate(x, y, z, 0.2)
    for k in range(4):
        s = box((x - 0.07 + 0.05 * k, y + 0.02 * (k % 2), z + 0.05), (0.045, 0.12, 0.05), YAMCUT, bevel=0.012, name='YamSlice')
        s.rotation_euler.z = 0.2; o.append(s)
    o += [cyl((x + 0.12, y - 0.1, z + 0.035), 0.05, 0.03, SAUCE, verts=20, name='Sauce')]
    return o

GOODS = {
    'ugu': g_ugu, 'onugbu': g_onugbu, 'tomato': g_tomato, 'ose': g_ose, 'yabasi': g_yabasi,
    'osikapa': g_osikapa, 'egwusi': g_egwusi, 'ede': g_ede, 'agwa': g_agwa,
    'mmanu': g_mmanu, 'mmanu_opapa': g_mmanu_opapa, 'ayiya': g_ayiya, 'okporoko': g_okporoko, 'anu': g_anu, 'okuko': g_okuko,
    'ji': g_ji, 'nnu': g_nnu,
}
DISHES = {'dish_egwusi': dish_egwusi, 'dish_jollof': dish_jollof, 'dish_onugbu': dish_onugbu, 'dish_ji': dish_ji}

# ═══ items (12/11, replace the old 16x16 pixel sprites): the village path's things, clear 3D, 3/4 view ═══
#   blender -b -P art/blender/igbo_market_live.py -- <repo>/public/world/igbo/items 100 - items
def i_rod(a, b, r, m, r2=None, verts=8):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2 if r2 is not None else r, depth=d.length, location=(a + b) / 2)
    ob = bpy.context.object; ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    link(ob, m); [setattr(p, 'use_smooth', True) for p in ob.data.polygons]
    return ob
def i_goat(x, y, z):
    body = mat('GoatW', '#e8e0d0'); horn = mat('Horn', '#3a3028')
    ball((x, y, z + 0.5), (0.42, 0.2, 0.2), body)
    for dx in (-0.28, 0.28):
        for dy in (-0.11, 0.11):
            cyl((x + dx, y + dy, z + 0.2), 0.035, 0.4, body, verts=6)
    ball((x + 0.5, y, z + 0.72), (0.15, 0.09, 0.1), body)
    i_rod((x + 0.4, y, z + 0.55), (x + 0.5, y, z + 0.7), 0.07, body, verts=8)
    for dy in (-0.05, 0.05):
        i_rod((x + 0.47, y + dy, z + 0.8), (x + 0.38, y + dy * 1.6, z + 0.95), 0.018, horn, r2=0.006, verts=5)
    ball((x + 0.6, y, z + 0.66), (0.03, 0.03, 0.05), horn)
    ball((x - 0.42, y, z + 0.6), (0.06, 0.03, 0.05), body)
def i_hen(x, y, z):
    body = mat('HenR', '#a0522d'); beak = mat('Beak', '#e0a426')
    ball((x, y, z + 0.24), (0.16, 0.11, 0.12), body)
    ball((x + 0.13, y, z + 0.36), (0.065, 0.06, 0.07), body)
    ball((x + 0.14, y, z + 0.44), (0.04, 0.012, 0.03), mat('Comb', '#c0392b'))
    ball((x + 0.2, y, z + 0.36), (0.03, 0.015, 0.015), beak)
    ball((x - 0.16, y, z + 0.32), (0.06, 0.03, 0.09), body)
    for dy in (-0.04, 0.04):
        cyl((x, y + dy, z + 0.08), 0.012, 0.16, beak, verts=4)
def i_dog(x, y, z):
    fur = mat('DogFur', '#b07a45'); dark = mat('DogDark', '#4a2e1a')
    ball((x, y, z + 0.4), (0.34, 0.14, 0.15), fur)
    for dx in (-0.22, 0.22):
        for dy in (-0.08, 0.08):
            cyl((x + dx, y + dy, z + 0.16), 0.03, 0.32, fur, verts=6)
    i_rod((x + 0.28, y, z + 0.45), (x + 0.38, y, z + 0.6), 0.06, fur, verts=8)
    ball((x + 0.42, y, z + 0.62), (0.12, 0.08, 0.08), fur)
    ball((x + 0.55, y, z + 0.59), (0.06, 0.045, 0.04), fur)
    ball((x + 0.61, y, z + 0.6), (0.018, 0.02, 0.016), dark)
    for dy in (-0.05, 0.05):
        ball((x + 0.38, y + dy, z + 0.72), (0.025, 0.015, 0.05), dark)
    i_rod((x - 0.32, y, z + 0.45), (x - 0.45, y, z + 0.6), 0.02, fur, r2=0.01, verts=6)
def i_pot(x, y, z):
    clay = noisy('PotClay', '#9a4f2a', '#6e3519', scale=30, detail=6, rough=0.9)
    ball((x, y, z + 0.16), (0.19, 0.19, 0.16), clay)
    cyl((x, y, z + 0.3), 0.11, 0.05, clay, verts=24)
    cyl((x, y, z + 0.33), 0.13, 0.02, clay, verts=24)
def i_chest(x, y, z, open_=False):
    wood = noisy('ChestWood', '#8a5a2e', '#5e3a1a', scale=18, detail=6, rough=0.85); band = mat('ChestBand', '#c9a227', 0.4)
    box((x, y, z + 0.13), (0.5, 0.32, 0.26), wood, bevel=0.02)
    for dx in (-0.17, 0.17):
        box((x + dx, y, z + 0.13), (0.04, 0.33, 0.27), band, bevel=0.005)
    if open_:
        box((x, y + 0.17, z + 0.42), (0.5, 0.06, 0.32), wood, bevel=0.02)
        gold = mat('Gold', '#e8c24a', 0.3)
        for i in range(9):
            ball((x - 0.18 + (i % 5) * 0.09, y - 0.08 + (i // 5) * 0.1, z + 0.27 + (i % 2) * 0.02), (0.04, 0.04, 0.012), gold)
    else:
        box((x, y, z + 0.29), (0.5, 0.32, 0.07), wood, bevel=0.02)
        box((x, y - 0.165, z + 0.22), (0.06, 0.01, 0.07), band, bevel=0.003)
ITEMS = {'ewu': (i_goat, 1.5), 'okuko': (i_hen, 0.7), 'nkita': (i_dog, 1.4), 'ji': (g_ji, 0.55), 'ite': (i_pot, 0.55),
         'akpati': (i_chest, 0.75), 'akpati_open': (lambda x, y, z: i_chest(x, y, z, True), 0.85)}
if M_MODE == 'items':
    daylight(2.4, '#bcd6ee', 0.8)
    ld = bpy.data.lights.new('Fill', 'AREA'); ld.energy = 60; ld.size = 2; ld.color = (1.0, 0.95, 0.88)
    lo = bpy.data.objects.new('Fill', ld); scene.collection.objects.link(lo); lo.location = (-0.8, -1.4, 1.6)
    lo.rotation_euler = (Vector((0, 0, 0.1)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
    setup_render(512, 512, 64)
    scene.render.resolution_percentage = int(M_PCT)
    scene.render.film_transparent = True; scene.render.image_settings.color_mode = 'RGBA'
    os.makedirs(M_OUT, exist_ok=True)
    for name, (fn, size) in ITEMS.items():
        before = set(bpy.data.objects)
        cx = 0.08 if name in ('ewu', 'nkita') else 0.0
        cam = camera((cx, -1.5 * size / 0.62, 1.45 * size / 0.62), (cx, 0.0, size * 0.3), 50)
        cam.data.type = 'ORTHO'; cam.data.ortho_scale = size
        fn(0.0, 0.0, 0.0)
        bpy.context.view_layer.update()
        scene.render.filepath = os.path.join(M_OUT, name + '.webp')
        bpy.ops.render.render(write_still=True)
        print('item', name, os.path.getsize(scene.render.filepath) // 1024, 'KB')
        for o in set(bpy.data.objects) - before:
            if o.type in ('MESH', 'CAMERA'):
                bpy.data.objects.remove(o, do_unlink=True)
    print('done items')
    raise SystemExit(0)

# ═══ icons: every good / dish alone, 3/4 view, transparent ═══════════════════
if M_MODE == 'icons' or M_MODE.startswith('icons:'):
    want = M_MODE.split(':', 1)[1].split(',') if ':' in M_MODE else None
    daylight(2.4, '#bcd6ee', 0.8)
    ld = bpy.data.lights.new('Fill', 'AREA'); ld.energy = 60; ld.size = 2; ld.color = (1.0, 0.95, 0.88)
    lo = bpy.data.objects.new('Fill', ld); scene.collection.objects.link(lo); lo.location = (-0.8, -1.4, 1.6)
    lo.rotation_euler = (Vector((0, 0, 0.1)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
    cam = camera((0.0, -1.5, 1.45), (0.0, 0.0, 0.08), 50)
    cam.data.type = 'ORTHO'; cam.data.ortho_scale = 0.62
    setup_render(256, 256, 48)
    scene.render.resolution_percentage = int(M_PCT)
    scene.render.film_transparent = True; scene.render.image_settings.color_mode = 'RGBA'
    os.makedirs(M_OUT, exist_ok=True)
    for name, fn in {**GOODS, **DISHES}.items():
        if want and name not in want:
            continue
        before = set(bpy.data.objects)
        objs = fn(0.0, 0.0, 0.0)
        bpy.context.view_layer.update()
        scene.render.filepath = os.path.join(M_OUT, name + '.webp')
        bpy.ops.render.render(write_still=True)
        print('icon', name, os.path.getsize(scene.render.filepath) // 1024, 'KB')
        for o in set(bpy.data.objects) - before:
            if o.type == 'MESH':
                bpy.data.objects.remove(o, do_unlink=True)
    print('done icons')
    raise SystemExit(0)

# ═══ the market plaza ═════════════════════════════════════════════════════════
plane((0, 0, -0.01), 30, 30, EARTH, name='Ground')
# the path home: from the bottom edge up into the plaza
for k in range(16):                                                       # worn earth: soft overlapping patches
    ball((0.18 * math.sin(k * 0.55), -4.3 + k * 0.24, -0.02 + k * 0.0004), (0.62 + 0.08 * math.sin(k * 1.7), 0.34, 0.025), PATH, name='PathBit')
for k in range(14):                                                       # stepping stones along the path
    s = ball((random.uniform(-0.45, 0.45), random.uniform(-4.0, -1.9), 0.0), (0.1, 0.075, 0.02), mat('Pebble', '#b7a58a', 0.9), name='Stone')
# the back of the market: a raffia screen, other stalls' zinc roofs, palms
box((0, 3.55, 1.0), (12, 0.08, 2.0), RAFFIA, bevel=0, name='RaffiaScreen')
for x in (-5.0, -2.5, 0.0, 2.5, 5.0):
    cyl((x, 3.5, 1.0), 0.05, 2.0, WOODD, verts=8, name='ScreenPost')
for (x, m) in ((-4.0, ZINC), (-1.3, RUSTZ), (1.4, ZINC), (4.1, RUSTZ)):
    box((x, 4.4, 2.3), (2.6, 1.4, 0.04), m, bevel=0, name='BackRoof', rot=(math.radians(10), 0, 0))
palm(-5.2, 5.2, 6.0, 0.1); palm(5.0, 5.6, 5.5, -0.1); palm(-1.6, 6.2, 6.5, 0.05); tree(-6.2, 4.6, 1.1); tree(6.4, 4.4, 1.0)
# baskets + a bench at the sides (decoration, also blocks)
for (x, y) in ((-3.95, -0.2), (-3.85, -0.85), (-4.0, -1.5)):
    cyl((x, y, 0.17), 0.24, 0.34, BASK, name='SideBasket')
yams(-3.95, -0.2, 0.33, 4)
for k in range(6):
    ball((-3.85 + 0.08 * math.cos(k), -0.85 + 0.08 * math.sin(k), 0.36), (0.07, 0.07, 0.07), mat('Orange', '#e8901e', 0.45), name='Orange')
BX, BY = 3.95, -0.7
box((BX, BY, 0.3), (0.5, 1.4, 0.06), WOOD, name='Bench')
for dy in (-0.6, 0.6):
    box((BX, BY + dy, 0.14), (0.4, 0.06, 0.28), WOODD, bevel=0.005, name='BenchLeg')

# ── the three stalls ─────────────────────────────────────────────────────────
TH, TD, TW = 0.72, 0.72, 2.15                                              # table height, depth, width
STALLS = {
    # name: (centre x, table centre y, cloth, goods on the table (left -> right), the seller)
    'veg':   (-2.75, 1.6, CLOTHS3[0], ['ugu', 'onugbu', 'tomato', 'ose', 'yabasi'], 'woman'),
    'grain': (0.0, 1.6, CLOTHS3[1], ['osikapa', 'egwusi', 'ede', 'agwa'], 'ugo'),
    'oil':   (2.75, 1.6, CLOTHS3[2], ['mmanu', 'mmanu_opapa', 'ayiya', 'okporoko', 'anu', 'okuko'], 'elder'),
}
S = 1.6                                                                     # goods read at phone size
stall_objs, good_at = {}, {}
for name, (cx, cy, cloth, goods, _) in STALLS.items():
    o = [box((cx, cy, TH), (TW, TD, 0.06), WOOD, name='StallTop'),
         box((cx, cy - TD / 2 + 0.02, TH / 2), (TW, 0.03, TH), cloth, bevel=0, name='StallCloth')]
    for sx in (-1, 1):
        o.append(box((cx + sx * (TW / 2 - 0.06), cy - TD / 2 + 0.06, TH / 2), (0.07, 0.07, TH), WOODD, bevel=0.005, name='StallLeg'))
    n = len(goods)
    # goods in two staggered rows when there are many
    for i, gname in enumerate(goods):
        if n <= 5:
            gx, gy = cx - TW / 2 + TW * (i + 0.5) / n, cy + (0.08 if i % 2 else -0.08)
        else:
            col, row = i % 3, i // 3
            gx, gy = cx - TW / 2 + TW * (col + 0.5) / 3 + (0.18 if row else 0), cy + (0.15 if row else -0.13)
        before = set(bpy.data.objects)
        GOODS[gname](gx, gy, TH + 0.03)
        new = [ob for ob in set(bpy.data.objects) - before if ob.type == 'MESH']
        for ob in new:                                                         # scale each good about its own spot
            ob.scale = tuple(v * S for v in ob.scale)
            ob.location.x = gx + (ob.location.x - gx) * S; ob.location.y = gy + (ob.location.y - gy) * S
            ob.location.z = TH + 0.03 + (ob.location.z - TH - 0.03) * S
        o += new
        good_at[gname] = (gx, gy)
    stall_objs[name] = o
    # the lean-to roof behind the seller (zinc on posts) + a crate (in the base picture)
    box((cx, cy + 1.05, 2.25), (TW + 0.5, 1.1, 0.04), ZINC if name != 'grain' else RUSTZ, bevel=0, name='StallRoof', rot=(math.radians(-14), 0, 0))
    for sx in (-1, 1):
        cyl((cx + sx * (TW / 2 + 0.15), cy + 0.6, 1.05), 0.04, 2.1, WOODD, verts=8, name='RoofPost')
    box((cx + 0.75, cy + 0.85, 0.2), (0.45, 0.35, 0.4), WOODD, bevel=0.01, name='Crate')

# ── light + camera: EXACTLY the live kitchen's (same character size) ─────────
daylight(2.8, '#bcd6ee', 0.8)
ld = bpy.data.lights.new('Fill', 'AREA'); ld.energy = 420; ld.size = 9; ld.color = (1.0, 0.95, 0.88)
lo = bpy.data.objects.new('Fill', ld); scene.collection.objects.link(lo); lo.location = (0, -3.0, 5.0)
lo.rotation_euler = (Vector((0, 0.8, 0)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
IW, IH = 960, 720
cam = camera((0.0, -6.25, 7.0), (0.0, 0.9, 0.0), 50)                       # kitchen camera moved up the plaza by 0.35
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 8.7
bpy.context.view_layer.update()
setup_render(IW, IH, 64)
scene.render.resolution_percentage = int(M_PCT)

def P(x, y, z=0.0):
    p = pt(cam, (x, y, z)); return [round(p[0], 3), round(p[1], 3)]
o0, ox, oy = P(0, 0), P(1, 0), P(0, 1)
up = P(0, 0, 1)
def bx(x0, x1, y0, y1, z0, z1): return boxpct(cam, cuboid(x0, x1, y0, y1, z0, z1))

FRONT = 1.6 - TD / 2                                                      # front edge of the tables
out = {
    'w': IW, 'h': IH,
    'proj': {'o': o0, 'ex': [ox[0] - o0[0], ox[1] - o0[1]], 'ey': [oy[0] - o0[0], oy[1] - o0[1]]},
    'upPct': round(o0[1] - up[1], 3),
    'bounds': [-3.5, 3.5, -2.7, FRONT - 0.05],
    'door': [0.0, -2.55],                                                    # where you arrive / leave (the path home)
    'blocks': [
        *[[cx - TW / 2 - 0.05, cx + TW / 2 + 0.05, FRONT - 0.02, 9] for (cx, _, _, _, _) in STALLS.values()],
        [-4.3, -3.6, -1.8, 0.1],                                               # side baskets
        [BX - 0.3, BX + 0.3, BY - 0.75, BY + 0.75],                            # bench
    ],
    'items': {
        **{name: {'at': [cx + 0.25, FRONT - 0.45], 'box': bx(cx - TW / 2, cx + TW / 2, cy - TD / 2, cy + TD / 2, 0, TH + 0.45), 'y': cy - TD / 2}
           for name, (cx, cy, _, _, _) in STALLS.items()},
        'home': {'at': [0.0, -2.55], 'box': bx(-0.7, 0.7, -3.4, -2.3, 0, 0.1), 'y': -2.8},
        'bench': {'at': [BX - 0.55, BY], 'box': bx(BX - 0.3, BX + 0.3, BY - 0.75, BY + 0.75, 0, 0.45), 'y': BY},
    },
    'seat': [BX - 0.05, BY],
    # sellers stand behind their tables (feet on the floor), facing you
    'sellers': {name: {'p': [cx - 0.35, cy + 0.6], 'who': who} for name, (cx, cy, _, _, who) in STALLS.items()},
    'goods': {name: goods for name, (_, _, _, goods, _) in STALLS.items()},
    'goodAt': {g: P(x, y, TH + 0.25) for g, (x, y) in good_at.items()},
    'occluders': {name: cy - TD / 2 for name, (_, cy, _, _, _) in STALLS.items()},
}

# ── render the layers ────────────────────────────────────────────────────────
ALL_STALL = set(o for v in stall_objs.values() for o in v)
def render(name, show, transparent):
    for o in bpy.data.objects:
        if o.type != 'MESH':
            continue
        o.hide_render = False
        o.is_holdout = transparent and o not in show
        if transparent and o not in show and o.name.startswith(('Ground', 'PathBit')):
            o.hide_render = True
    scene.render.film_transparent = transparent
    scene.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    scene.render.filepath = os.path.join(M_OUT, name + '.webp')
    bpy.ops.render.render(write_still=True)
    print('rendered', name, os.path.getsize(scene.render.filepath) // 1024, 'KB')

os.makedirs(M_OUT, exist_ok=True)
only = None if M_MODE == 'market' else M_MODE.split(',')
if not only or 'market' in only:
    render('market', [], False)
for name, objs in stall_objs.items():
    if not only or name in only:
        render('market_' + name, objs, True)
if M_JSON:
    os.makedirs(os.path.dirname(M_JSON), exist_ok=True)
    json.dump(out, open(M_JSON, 'w'), indent=1)
print(json.dumps(out)[:500])
print('done market')
