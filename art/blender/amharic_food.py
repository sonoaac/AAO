# Amharic food icons for cooking with Emama (12/18, src/features/live/dishes_am.ts): igbo_market_live.py's icon mode with
# new goods + dishes. Ingredients that are the same thing reuse other languages' icons (copied by name, COPY):
#   shinkurt (onion) = Somali basal, zeyit (oil) = Somali saliid, doro (chicken) = Chichewa nkhuku, inkulal (eggs) = Twi nkesua
# New renders:
#   shiro         a bowl of orange-yellow shiro powder (ground roasted chickpeas + spices)
#   misir         a bowl of small red split lentils
#   injera        a folded grey-tan injera with its many little holes, on a plate
#   kibe          a lump of pale spiced butter (niter kibbeh) in a small bowl
#   dish_shiro    injera on a round tray with a pool of orange shiro wat in the middle
#   dish_misir    injera with red lentil wat
#   dish_firfir   a bowl of injera pieces soaked in red berbere sauce
#   dish_dorowat  injera with dark red doro wat, a chicken leg and a hard-boiled egg
#
#   blender -b -P art/blender/amharic_food.py -- <repo>/public/world/amharic/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(os.path.dirname(OUTD), '..')
COPY = {'shinkurt': 'somali/food/basal', 'zeyit': 'somali/food/saliid', 'doro': 'chichewa/food/nkhuku', 'inkulal': 'twi/food/nkesua'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
SHIROP = noisy('ShiroPowder', '#e0a050', '#c8843a', scale=120, detail=6, rough=0.95)
LENTIL = noisy('Lentil', '#d8642a', '#b84a1e', scale=60, detail=4, rough=0.6)
INJERA = noisy('Injera', '#cdbb9a', '#8e7c62', scale=180, detail=8, rough=0.95)
BUTTER = noisy('Kibe', '#f2dc8a', '#e6c868', scale=20, detail=3, rough=0.4)
SHIROW = noisy('ShiroWat', '#c8742a', '#a85a1e', scale=30, detail=3, rough=0.3)
MISIRW = noisy('MisirWat', '#b8321a', '#902412', scale=40, detail=4, rough=0.35)
DOROW = noisy('DoroWat', '#7a1e10', '#5a140a', scale=30, detail=3, rough=0.3)
FIRFIR = noisy('Firfir', '#b8401e', '#8a2c14', scale=50, detail=5, rough=0.5)
CHICK = noisy('ChickenLeg', '#7a3418', '#5a2410', scale=20, detail=3, rough=0.4)
EGGW = mat('EggWhite', '#f4f1ea', 0.35)
def tray(x, y, z, r=0.22):
    return d_plate(x, y, z, r) + [ball((x, y, z + 0.018), (r * 0.9, r * 0.9, 0.012), INJERA, name='InjeraBed')]
def g_shiro(x, y, z):
    return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.135, 0.135, 0.055), SHIROP, name='Shiro')]
def g_misir(x, y, z):
    o = bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.075), (0.135, 0.135, 0.04), LENTIL, name='LentilBed')]
    import random as _r
    for k in range(22):
        o.append(ball((x + _r.uniform(-0.1, 0.1), y + _r.uniform(-0.1, 0.1), z + 0.11), (0.016, 0.016, 0.01), LENTIL, name='Lentil'))
    return o
def g_injera(x, y, z):
    o = d_plate(x, y, z, 0.18)
    for k in range(2):                                                     # folded in quarters, two pieces
        o.append(ball((x - 0.05 + k * 0.09, y - 0.02 + k * 0.03, z + 0.03 + k * 0.012), (0.11, 0.08, 0.018), INJERA, name='Injera'))
    return o
def g_kibe(x, y, z):
    return bowl(x, y, z, 0.12, 0.07, BASIN, BASIN) + [ball((x, y, z + 0.09), (0.09, 0.085, 0.06), BUTTER, name='Butter')]
def dish_shiro(x, y, z):
    return tray(x, y, z) + [ball((x, y, z + 0.035), (0.09, 0.085, 0.022), SHIROW, name='ShiroWat')]
def dish_misir(x, y, z):
    return tray(x, y, z) + [ball((x + 0.02, y, z + 0.035), (0.09, 0.08, 0.024), MISIRW, name='MisirWat'),
                            ball((x - 0.11, y + 0.06, z + 0.04), (0.06, 0.045, 0.02), INJERA, name='InjeraRoll')]
def dish_firfir(x, y, z):
    o = bowl(x, y, z, 0.17, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.15, 0.15, 0.05), FIRFIR, name='FirfirBed')]
    import random as _r
    for k in range(9):
        o.append(ball((x + _r.uniform(-0.09, 0.09), y + _r.uniform(-0.09, 0.09), z + 0.12), (0.04, 0.03, 0.012), FIRFIR, name='InjeraPiece'))
    return o
def dish_dorowat(x, y, z):
    o = tray(x, y, z) + [ball((x, y, z + 0.035), (0.11, 0.1, 0.024), DOROW, name='DoroWat')]
    o.append(ball((x - 0.03, y + 0.01, z + 0.07), (0.07, 0.035, 0.03), CHICK, name='Leg'))
    o.append(ball((x + 0.05, y - 0.03, z + 0.07), (0.032, 0.032, 0.04), EGGW, name='Egg'))
    return o
GOODS = {'shiro': g_shiro, 'misir': g_misir, 'injera': g_injera, 'kibe': g_kibe}
DISHES = {'dish_shiro': dish_shiro, 'dish_misir': dish_misir, 'dish_firfir': dish_firfir, 'dish_dorowat': dish_dorowat}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
