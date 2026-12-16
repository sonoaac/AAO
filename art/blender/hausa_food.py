# Hausa food icons for cooking with Inna (12/13, src/features/live/dishes_ha.ts): igbo_market_live.py's icon mode with
# new goods + dishes. Ingredients that are the same thing reuse the Igbo / Yoruba icons (copied by name, see COPY).
#   kuka     ground baobab leaves (grey-green powder)    daddawa  fermented locust-bean cakes (dark balls)
#   dish_tuwo     tuwon shinkafa balls + miyan kuka      dish_kosai  ƙosai fritters on a plate
#   dish_kuka     miyan kuka with meat + tuwo           dish_doya  boiled yam with pepper sauce (= the Igbo ji icon)
#
#   blender -b -P art/blender/hausa_food.py -- <repo>/public/world/hausa/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(os.path.dirname(OUTD), '..')
COPY = {'doya': 'igbo/food/ji', 'shinkafa': 'igbo/food/osikapa', 'mangyada': 'igbo/food/mmanu_opapa', 'albasa': 'igbo/food/yabasi',
        'nama': 'igbo/food/anu', 'gishiri': 'igbo/food/nnu', 'barkono': 'igbo/food/ose', 'wake': 'yoruba/food/ewa', 'dish_doya': 'igbo/food/dish_ji'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
KUKA = noisy('KukaPowder', '#7d8a5a', '#66724a', scale=90, detail=8, rough=1.0)
DADDAWA = noisy('Daddawa', '#3a2618', '#24160e', scale=50, detail=6, rough=0.7)
TUWO = mat('TuwoShinkafa', '#f3efe4', 0.6)
KUKASOUP = noisy('KukaSoup', '#3e4a22', '#2c3a18', scale=30, detail=5, rough=0.3)
KOSAI = noisy('Kosai', '#c98a30', '#a8621c', scale=25, detail=5, rough=0.5)
def g_kuka(x, y, z):    return bowl(x, y, z, 0.17, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.155, 0.155, 0.07), KUKA, name='KukaTop')]
def g_daddawa(x, y, z): return bowl(x, y, z, 0.13, 0.06) + heap(x, y, z + 0.06, DADDAWA, 0.045, 6, 0.08, 0.8, 'Daddawa')
def dish_tuwo(x, y, z):
    return d_plate(x + 0.08, y + 0.02, z, 0.16) + [ball((x + 0.06 + 0.08 * k, y + 0.03 - 0.02 * k, z + 0.07), (0.07, 0.07, 0.06), TUWO, name='Tuwo') for k in range(2)] + \
        d_soup(x - 0.12, y - 0.03, z, KUKASOUP, MEAT)
def dish_kuka(x, y, z):
    return d_soup(x, y, z, KUKASOUP, MEAT) + [ball((x + 0.04 * k - 0.04, y + 0.03 * (k % 2), z + 0.1), (0.03, 0.022, 0.015), DADDAWA, name='Bit') for k in range(3)] + \
        d_plate(x + 0.17, y + 0.1, z, 0.09) + [ball((x + 0.17, y + 0.1, z + 0.05), (0.06, 0.06, 0.05), TUWO, name='Tuwo')]
def dish_kosai(x, y, z):
    o = d_plate(x, y, z, 0.2)
    for k, (dx, dy) in enumerate(((-0.07, -0.03), (0.05, -0.05), (-0.02, 0.07), (0.09, 0.05), (0.0, 0.0))):
        o.append(ball((x + dx, y + dy, z + 0.055 + (0.03 if k == 4 else 0)), (0.055, 0.05, 0.04), KOSAI, name='Kosai'))
    return o
GOODS = {'kuka': g_kuka, 'daddawa': g_daddawa}
DISHES = {'dish_tuwo': dish_tuwo, 'dish_kuka': dish_kuka, 'dish_kosai': dish_kosai}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
