# Zulu food icons for cooking with Mama (12/14, src/features/live/dishes_zu.ts): igbo_market_live.py's icon mode with
# new goods + dishes. Ingredients that are the same thing reuse the Igbo / Yoruba icons (copied by name, see COPY).
#   impuphu   white maize meal in a bowl                ithanga   a pumpkin, one slice cut
#   isitambu  samp (crushed dried maize) in a bowl
#   dish_amadumbe  boiled amadumbe halves              dish_uphuthu   crumbly uphuthu + a bowl of amasi
#   dish_isijingi  soft orange isijingi                dish_umngqusho samp and beans with a spoon of stew
#
#   blender -b -P art/blender/zulu_food.py -- <repo>/public/world/zulu/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(os.path.dirname(OUTD), '..')
COPY = {'amadumbe': 'igbo/food/ede', 'ubhontshisi': 'yoruba/food/ewa', 'anyanisi': 'igbo/food/yabasi',
        'usawoti': 'igbo/food/nnu', 'upelepele': 'igbo/food/ose'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
MEAL = noisy('MaizeMeal', '#f6f2e6', '#e8e2d0', scale=70, detail=4, rough=1.0)
SAMP = noisy('Samp', '#efe6cc', '#ddd0aa', scale=26, detail=5, rough=0.8)
PUMP = noisy('Pumpkin', '#d9822a', '#b8651c', scale=10, detail=4, rough=0.6)
PUMPIN = mat('PumpkinIn', '#f0a640', 0.6)
STEM = mat('PumpkinStem', '#5a6a30', 0.7)
PHUTHU = noisy('Phuthu', '#f4efe0', '#e2d8bc', scale=90, detail=8, rough=1.0)
AMASI = mat('Amasi', '#f8f5ec', 0.3)
JINGI = noisy('Jingi', '#e8962e', '#d07c22', scale=18, detail=4, rough=0.5)
TARO = noisy('BoiledTaro', '#d9cdb8', '#bba98c', scale=30, detail=5, rough=0.6)
TAROSKIN = noisy('TaroSkin', '#6a4a34', '#4a3424', scale=40, detail=6, rough=0.9)
BEAN = mat('SugarBean', '#7a3e2e', 0.4)
STEW = noisy('Stew', '#a8401e', '#7a2c14', scale=18, detail=4, rough=0.4)
def g_impuphu(x, y, z): return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.14, 0.14, 0.06), MEAL, name='Meal')]
def g_isitambu(x, y, z):
    o = bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.075), (0.14, 0.14, 0.045), SAMP, name='SampHeap')]
    for k in range(14):
        a = k * 2.4; r = 0.03 + (k % 5) * 0.022
        o.append(ball((x + r * math.cos(a), y + r * math.sin(a), z + 0.11), (0.014, 0.012, 0.01), SAMP, name='Kernel'))
    return o
def g_ithanga(x, y, z):
    o = [ball((x - 0.05, y + 0.02, z + 0.1), (0.13, 0.13, 0.1), PUMP, name='Pumpkin'),
         cyl((x - 0.05, y + 0.02, z + 0.21), 0.015, 0.04, STEM, verts=6, name='Stem')]
    s = ball((x + 0.12, y - 0.06, z + 0.03), (0.08, 0.04, 0.03), PUMPIN, name='Slice'); s.rotation_euler = (0, 0, 0.4)
    return o + [s]
def dish_amadumbe(x, y, z):
    o = d_plate(x, y, z, 0.2)
    for k, (dx, dy) in enumerate(((-0.07, -0.02), (0.05, -0.05), (0.0, 0.06), (0.08, 0.05))):
        o.append(ball((x + dx, y + dy, z + 0.045), (0.05, 0.04, 0.035), TARO if k % 2 else TAROSKIN, name='Dumbe'))
    return o
def dish_uphuthu(x, y, z):
    o = d_plate(x - 0.04, y, z, 0.17) + [ball((x - 0.04, y, z + 0.04), (0.11, 0.1, 0.04), PHUTHU, name='PhuthuBase')]
    for k in range(46):
        a = k * 2.39; r = (k % 9) * 0.012
        o.append(ball((x - 0.04 + r * math.cos(a), y + r * math.sin(a), z + 0.06 + (9 - k % 9) * 0.004), (0.02, 0.018, 0.015), PHUTHU, name='Crumb'))
    o += bowl(x + 0.14, y + 0.09, z, 0.07, 0.05, BASIN, BASIN) + [cyl((x + 0.14, y + 0.09, z + 0.058), 0.064, 0.004, AMASI, verts=20, name='Amasi')]
    return o
def dish_isijingi(x, y, z):
    return d_plate(x, y, z, 0.2) + [ball((x, y, z + 0.055), (0.13, 0.12, 0.05), JINGI, name='Jingi')]
def dish_umngqusho(x, y, z):
    o = d_plate(x, y, z, 0.2) + [ball((x - 0.02, y, z + 0.045), (0.13, 0.12, 0.035), SAMP, name='SampBase')]
    for k in range(18):
        a = k * 2.2; r = 0.02 + (k % 6) * 0.018
        o.append(ball((x - 0.02 + r * math.cos(a), y + r * math.sin(a), z + 0.075), (0.016, 0.011, 0.01), BEAN if k % 3 == 0 else SAMP, name='K'))
    o.append(ball((x + 0.1, y - 0.07, z + 0.04), (0.06, 0.05, 0.02), STEW, name='Stew'))
    return o
GOODS = {'impuphu': g_impuphu, 'isitambu': g_isitambu, 'ithanga': g_ithanga}
DISHES = {'dish_amadumbe': dish_amadumbe, 'dish_uphuthu': dish_uphuthu, 'dish_isijingi': dish_isijingi, 'dish_umngqusho': dish_umngqusho}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
