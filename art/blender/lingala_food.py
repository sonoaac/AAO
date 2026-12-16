# Lingala food icons for cooking with Mama (12/14, src/features/live/dishes_ln.ts): igbo_market_live.py's icon mode with
# new goods + dishes. Ingredients that are the same thing reuse the Igbo / Swahili icons (copied by name, COPY).
#   pondu   pounded cassava leaves in a bowl          mwambe  red-orange palm-nut paste in a bowl
#   dish_pondu    dark green pondu beside a ball of fufu
#   dish_madesu   a bowl of brown bean stew beside rice
#   dish_makemba  golden fried plantain slices
#   dish_mwambe   chicken pieces in red-orange mwambe sauce beside rice
#
#   blender -b -P art/blender/lingala_food.py -- <repo>/public/world/lingala/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(os.path.dirname(OUTD), '..')
COPY = {'makemba': 'igbo/food/food_plantain', 'mafuta': 'swahili/food/mafuta', 'mbila': 'igbo/food/mmanu',
        'litungulu': 'igbo/food/yabasi', 'tomati': 'igbo/food/tomato', 'madesu': 'igbo/food/agwa', 'nsoso': 'igbo/food/okuko',
        'mbisi': 'igbo/food/okporoko', 'mungwa': 'igbo/food/nnu', 'pilipili': 'igbo/food/ose'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
PONDU = noisy('Pondu', '#2f4a22', '#3e6a2a', scale=40, detail=6, rough=0.6)
MWAMBE = noisy('Mwambe', '#b8401c', '#9a3214', scale=16, detail=4, rough=0.3)
FUFU = noisy('LnFufu', '#f2ecd8', '#e4dcc4', scale=40, detail=3, rough=0.5)
RICE = noisy('LnRice', '#f6f2e6', '#e6dfcc', scale=90, detail=6, rough=0.7)
BEANST = noisy('BeanStew', '#7a4a2a', '#5a2e1c', scale=30, detail=5, rough=0.4)
FRIED = noisy('Makemba', '#d89a2a', '#b06a1a', scale=24, detail=5, rough=0.5)
CHICK = noisy('LnChickenStew', '#8a4a22', '#6a3416', scale=20, detail=4, rough=0.6)
def g_pondu(x, y, z):
    return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.135, 0.135, 0.055), PONDU, name='Leaves')]
def g_mwambe(x, y, z):
    return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.135, 0.135, 0.05), MWAMBE, name='Paste')]
def dish_pondu(x, y, z):
    o = d_plate(x, y, z, 0.2) + [ball((x + 0.05, y, z + 0.04), (0.12, 0.11, 0.035), PONDU, name='Pondu')]
    o.append(ball((x - 0.1, y - 0.05, z + 0.05), (0.07, 0.07, 0.05), FUFU, name='Fufu'))
    return o
def dish_madesu(x, y, z):
    o = d_plate(x, y, z, 0.2) + bowl(x + 0.04, y, z + 0.01, 0.12, 0.05, BASIN, BASIN) + [ball((x + 0.04, y, z + 0.06), (0.11, 0.11, 0.02), BEANST, name='Beans')]
    o.append(ball((x - 0.12, y - 0.05, z + 0.035), (0.08, 0.07, 0.03), RICE, name='Rice'))
    return o
def dish_makemba(x, y, z):
    o = d_plate(x, y, z, 0.2)
    for k in range(9):
        a = k * 2.39; r = 0.03 + (k % 3) * 0.045
        o.append(cylp((x + r * math.cos(a), y + r * math.sin(a), z + 0.03 + (k % 2) * 0.012), 0.04, 0.018, FRIED) if 'cylp' in globals() else
                 ball((x + r * math.cos(a), y + r * math.sin(a), z + 0.03 + (k % 2) * 0.012), (0.045, 0.04, 0.014), FRIED, name='Slice'))
    return o
def dish_mwambe(x, y, z):
    o = d_plate(x, y, z, 0.2) + [ball((x + 0.05, y, z + 0.035), (0.12, 0.11, 0.025), MWAMBE, name='Sauce')]
    for k, (dx, dy) in enumerate(((0.03, -0.03), (0.08, 0.04))):
        o.append(ball((x + dx, y + dy, z + 0.065), (0.055, 0.04, 0.035), CHICK, name='Chicken'))
    o.append(ball((x - 0.12, y - 0.05, z + 0.035), (0.08, 0.07, 0.03), RICE, name='Rice'))
    return o
GOODS = {'pondu': g_pondu, 'mwambe': g_mwambe}
DISHES = {'dish_pondu': dish_pondu, 'dish_madesu': dish_madesu, 'dish_makemba': dish_makemba, 'dish_mwambe': dish_mwambe}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
