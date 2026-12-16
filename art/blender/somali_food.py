# Somali food icons for cooking with Hooyo (12/16, src/features/live/dishes_so.ts): igbo_market_live.py's icon mode with
# new goods + dishes. Ingredients that are the same thing reuse other languages' icons (copied by name, COPY).
#   xawaash        a bowl of the xawaash spice mix (cumin, cardamom, cloves)
#   sambuusi       three folded raw sambuusi triangles
#   dish_canjeero  a stack of thin canjeero with a glass of shaah
#   dish_iskukaris spiced rice with meat, a banana on the side
#   dish_sambuusi  golden fried sambuusi on a plate
#   dish_hilibari  goat meat with onion beside white rice
#
#   blender -b -P art/blender/somali_food.py -- <repo>/public/world/somali/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(os.path.dirname(OUTD), '..')
COPY = {'bariis': 'hausa/food/shinkafa', 'hilib': 'wolof/food/yapp', 'basal': 'wolof/food/soble', 'saliid': 'wolof/food/diw',
        'yaanyo': 'wolof/food/tamaate', 'bur': 'swahili/food/unga'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
SPICE = noisy('Xawaash', '#8a5a2a', '#6a3e1a', scale=110, detail=6, rough=0.9)
DOUGH = noisy('Dough', '#efe2c4', '#e0cfa8', scale=30, detail=3, rough=0.7)
FRIED = noisy('Fried', '#d2963a', '#b8742a', scale=30, detail=4, rough=0.45)
CANJ = noisy('Canjeero', '#e8d2a2', '#c9a874', scale=140, detail=7, rough=0.8)
SPRICE = noisy('SpicedRice', '#c8884a', '#a8683a', scale=90, detail=5, rough=0.6)
RICE = noisy('SoRice', '#f4efe2', '#e6dcc6', scale=90, detail=5, rough=0.7)
MEAT = noisy('SoMeat', '#6a2e1a', '#4e2010', scale=20, detail=4, rough=0.6)
ONION = noisy('SoOnion', '#e2c27a', '#c8a050', scale=24, detail=4, rough=0.4)
BANANA = noisy('Banana', '#e8c832', '#c8a420', scale=20, detail=3, rough=0.5)
TEA = noisy('Shaah', '#a85a22', '#8a4416', scale=10, detail=2, rough=0.2)
GLASS = mat('SoGlass', '#e8eef0', 0.15)
def tri(x, y, z, s, m, rz=0.0, name='Tri'):
    import bpy, math
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=s, radius2=s, depth=0.035, location=(x, y, z + 0.02), rotation=(0, 0, rz))
    o = bpy.context.object
    o.name = name
    o.data.materials.append(m)
    bev = o.modifiers.new('b', 'BEVEL'); bev.width, bev.segments = 0.012, 3
    return o
def g_xawaash(x, y, z):
    return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.135, 0.135, 0.05), SPICE, name='Spice')]
def g_sambuusi(x, y, z):
    return [tri(x - 0.07, y, z, 0.08, DOUGH, 0.3), tri(x + 0.07, y + 0.03, z, 0.08, DOUGH, 1.2), tri(x, y - 0.07, z + 0.03, 0.08, DOUGH, 2.2)]
def bed(x, y, z, m, r=0.1):
    return ball((x, y, z + 0.035), (r, r * 0.9, 0.035), m, name='Bed')
def dish_canjeero(x, y, z):
    o = d_plate(x - 0.04, y, z, 0.18)
    for k in range(3):
        o.append(ball((x - 0.04 + k * 0.01, y - k * 0.008, z + 0.02 + k * 0.012), (0.15, 0.14, 0.008), CANJ, name='Canjeero'))
    o.append(cyl((x + 0.16, y + 0.04, z + 0.06), 0.035, 0.12, GLASS) if 'cyl' in globals() else ball((x + 0.16, y + 0.04, z + 0.06), (0.035, 0.035, 0.06), GLASS, name='Glass'))
    o.append(ball((x + 0.16, y + 0.04, z + 0.07), (0.03, 0.03, 0.045), TEA, name='Tea'))
    return o
def dish_iskukaris(x, y, z):
    o = d_plate(x, y, z, 0.2) + [ball((x - 0.02, y, z + 0.035), (0.15, 0.14, 0.035), SPRICE, name='Rice')]
    for dx, dy in ((-0.05, 0.02), (0.03, -0.03), (0.0, 0.05)):
        o.append(ball((x + dx, y + dy, z + 0.07), (0.035, 0.03, 0.025), MEAT, name='Meat'))
    o.append(ball((x + 0.15, y - 0.06, z + 0.04), (0.035, 0.12, 0.03), BANANA, name='Banana'))
    return o
def dish_sambuusi(x, y, z):
    o = d_plate(x, y, z, 0.2)
    for k, (dx, dy, r) in enumerate(((-0.07, 0.0, 0.3), (0.07, 0.03, 1.2), (0.0, -0.07, 2.2), (0.0, 0.08, 0.8))):
        o.append(tri(x + dx, y + dy, z + 0.01 + k * 0.01, 0.075, FRIED, r, 'Sambuusi'))
    return o
def dish_hilibari(x, y, z):
    o = d_plate(x, y, z, 0.2) + [bed(x - 0.09, y - 0.03, z, RICE)]
    for dx, dy in ((0.05, -0.03), (0.09, 0.04), (0.03, 0.05)):
        o.append(ball((x + dx, y + dy, z + 0.06), (0.04, 0.035, 0.03), MEAT, name='Meat'))
    o.append(ball((x + 0.07, y + 0.01, z + 0.08), (0.08, 0.07, 0.015), ONION, name='Onion'))
    return o
GOODS = {'xawaash': g_xawaash, 'sambuusi': g_sambuusi}
DISHES = {'dish_canjeero': dish_canjeero, 'dish_iskukaris': dish_iskukaris, 'dish_sambuusi': dish_sambuusi, 'dish_hilibari': dish_hilibari}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
