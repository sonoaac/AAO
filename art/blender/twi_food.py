# Twi food icons for cooking with Maame (12/14, src/features/live/dishes_tw.ts): igbo_market_live.py's icon mode with
# new goods + dishes. Ingredients that are the same thing reuse the Igbo / Yoruba / Swahili icons (copied by name, COPY).
#   nkesua    three eggs in a bowl                    nkatee    groundnut paste in a bowl
#   kakadoro  a knob of ginger root
#   dish_ampesi      boiled yam + plantain with a spoon of red stew
#   dish_nkatenkwan  a bowl of groundnut soup with meat beside a ball of fufu
#   dish_kelewele    golden spiced plantain cubes
#   dish_eto         an orange mound of mashed yam with halved boiled eggs
#
#   blender -b -P art/blender/twi_food.py -- <repo>/public/world/twi/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(os.path.dirname(OUTD), '..')
COPY = {'bayere': 'igbo/food/ji', 'brodee': 'igbo/food/food_plantain', 'ngo': 'swahili/food/mafuta', 'abengo': 'igbo/food/mmanu',
        'gyeene': 'igbo/food/yabasi', 'ntoosi': 'igbo/food/tomato', 'nam': 'yoruba/food/eran',
        'nkyene': 'igbo/food/nnu', 'mako': 'igbo/food/ose'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
EGG = mat('EggShell', '#f1e6d2', 0.5)
EGGW = mat('EggWhite', '#fbf8f0', 0.4)
YOLK = mat('Yolk', '#f2b322', 0.4)
NKATE = noisy('Groundnut', '#b8743a', '#9a5a2a', scale=20, detail=4, rough=0.5)
GINGER = noisy('Ginger', '#c9a46a', '#a8844e', scale=30, detail=5, rough=0.8)
SOUP = noisy('NkateSoup', '#b8642c', '#9a4e22', scale=14, detail=3, rough=0.3)
FUFU = noisy('Fufu', '#f2ecd8', '#e4dcc4', scale=40, detail=3, rough=0.5)
YAMB = noisy('BoiledYam', '#efe4c6', '#dccfa8', scale=30, detail=4, rough=0.6)
PLANB = noisy('BoiledPlantain', '#e8b850', '#d09a36', scale=20, detail=4, rough=0.5)
KELE = noisy('Kelewele', '#c8661c', '#a84e14', scale=30, detail=5, rough=0.5)
ETO = noisy('Eto', '#e08a2a', '#c8701e', scale=22, detail=5, rough=0.6)
REDSTEW = noisy('RedStew', '#b83a1c', '#8a2a14', scale=18, detail=4, rough=0.4)
MEAT = noisy('Meat', '#6a3a24', '#4a2618', scale=20, detail=4, rough=0.6)
def g_nkesua(x, y, z):
    o = bowl(x, y, z, 0.15, 0.07, BASIN, BASIN)
    for k, (dx, dy) in enumerate(((-0.05, -0.02), (0.05, -0.03), (0.0, 0.05))):
        o.append(ball((x + dx, y + dy, z + 0.09), (0.045, 0.045, 0.06), EGG, name='Egg'))
    return o
def g_nkatee(x, y, z):
    return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.135, 0.135, 0.05), NKATE, name='Paste')]
def g_kakadoro(x, y, z):
    o = [ball((x, y, z + 0.05), (0.09, 0.05, 0.045), GINGER, name='Root')]
    for k, (dx, dy, s) in enumerate(((0.09, 0.04, 0.045), (-0.08, 0.05, 0.04), (0.02, -0.06, 0.035))):
        o.append(ball((x + dx, y + dy, z + 0.05), (s, s * 0.8, s * 0.8), GINGER, name='Knob'))
    return o
def dish_ampesi(x, y, z):
    o = d_plate(x, y, z, 0.2)
    for k, (dx, dy) in enumerate(((-0.08, -0.03), (-0.02, 0.06), (0.06, -0.06))):
        o.append(box((x + dx, y + dy, z + 0.04), (0.08, 0.05, 0.04), YAMB if k != 1 else PLANB, name='Piece'))
    o.append(ball((x + 0.08, y + 0.06, z + 0.03), (0.07, 0.06, 0.02), REDSTEW, name='Stew'))
    return o
def dish_nkatenkwan(x, y, z):
    o = d_plate(x, y, z, 0.2) + bowl(x + 0.03, y, z + 0.01, 0.12, 0.05, BASIN, BASIN) + [ball((x + 0.03, y, z + 0.06), (0.11, 0.11, 0.02), SOUP, name='Soup')]
    o.append(ball((x + 0.06, y + 0.03, z + 0.08), (0.035, 0.03, 0.02), MEAT, name='Meat'))
    o.append(ball((x - 0.12, y - 0.06, z + 0.05), (0.07, 0.07, 0.05), FUFU, name='Fufu'))
    return o
def dish_kelewele(x, y, z):
    o = d_plate(x, y, z, 0.2)
    for k in range(16):
        a = k * 2.39; r = 0.02 + (k % 5) * 0.025
        o.append(box((x + r * math.cos(a), y + r * math.sin(a), z + 0.035 + (k % 3) * 0.012), (0.05, 0.045, 0.04), KELE, name='Cube'))
    return o
def dish_eto(x, y, z):
    o = d_plate(x, y, z, 0.2) + [ball((x - 0.05, y, z + 0.055), (0.1, 0.1, 0.055), ETO, name='Eto')]
    for k, (dx, dy) in enumerate(((0.1, -0.05), (0.1, 0.06))):
        o.append(ball((x + dx, y + dy, z + 0.035), (0.06, 0.045, 0.03), EGGW, name='White'))
        o.append(ball((x + dx, y + dy, z + 0.058), (0.03, 0.025, 0.014), YOLK, name='Yolk'))
    return o
GOODS = {'nkesua': g_nkesua, 'nkatee': g_nkatee, 'kakadoro': g_kakadoro}
DISHES = {'dish_ampesi': dish_ampesi, 'dish_nkatenkwan': dish_nkatenkwan, 'dish_kelewele': dish_kelewele, 'dish_eto': dish_eto}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
