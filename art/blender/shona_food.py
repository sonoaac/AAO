# Shona food icons for cooking with Amai (12/14, src/features/live/dishes_sn.ts): igbo_market_live.py's icon mode with
# new goods + dishes. Ingredients that are the same thing reuse other languages' icons (copied by name, COPY).
#   dovi   peanut butter in a bowl
#   dish_sadza     a white mound of sadza beside green muriwo
#   dish_muriwo    greens in peanut-butter sauce beside sadza
#   dish_mupunga   rice with peanut butter
#   dish_huku      chicken pieces in tomato stew beside sadza
#
#   blender -b -P art/blender/shona_food.py -- <repo>/public/world/shona/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(os.path.dirname(OUTD), '..')
COPY = {'upfu': 'zulu/food/impuphu', 'muriwo': 'igbo/food/ugu', 'mupunga': 'hausa/food/shinkafa', 'hanyanisi': 'igbo/food/yabasi',
        'madomasi': 'igbo/food/tomato', 'mafuta': 'swahili/food/mafuta', 'huku': 'igbo/food/okuko', 'munyu': 'igbo/food/nnu',
        'mhiripiri': 'igbo/food/ose'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
DOVI = noisy('Dovi', '#a8763c', '#8a5a2a', scale=18, detail=4, rough=0.35)
SADZA = noisy('Sadza', '#f6f2e4', '#e8e2cc', scale=40, detail=3, rough=0.55)
GREENS = noisy('Muriwo', '#3e6a2a', '#2f5420', scale=40, detail=6, rough=0.6)
GREENDOVI = noisy('MuriwoDovi', '#5a5a22', '#6a4e22', scale=30, detail=5, rough=0.45)
RICE = noisy('SnRice', '#f6f2e6', '#e6dfcc', scale=90, detail=6, rough=0.7)
DOVIRICE = noisy('DoviRice', '#d8b88a', '#b8905a', scale=60, detail=6, rough=0.6)
STEW = noisy('HukuStew', '#b8401c', '#8a2e14', scale=16, detail=4, rough=0.35)
CHICK = noisy('SnChicken', '#8a4a22', '#6a3416', scale=20, detail=4, rough=0.6)
def g_dovi(x, y, z):
    return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.135, 0.135, 0.05), DOVI, name='Dovi')]
def mound(x, y, z, r=0.085):
    return ball((x, y, z + 0.05), (r, r * 0.9, 0.06), SADZA, name='Sadza')
def dish_sadza(x, y, z):
    return d_plate(x, y, z, 0.2) + [mound(x - 0.06, y, z, 0.1), ball((x + 0.1, y + 0.02, z + 0.03), (0.08, 0.07, 0.025), GREENS, name='Greens')]
def dish_muriwo(x, y, z):
    return d_plate(x, y, z, 0.2) + [ball((x + 0.05, y, z + 0.035), (0.11, 0.1, 0.03), GREENDOVI, name='Muriwo'), mound(x - 0.11, y - 0.04, z)]
def dish_mupunga(x, y, z):
    return d_plate(x, y, z, 0.2) + [ball((x, y, z + 0.04), (0.14, 0.13, 0.04), DOVIRICE, name='Rice')]
def dish_huku(x, y, z):
    o = d_plate(x, y, z, 0.2) + [ball((x + 0.05, y, z + 0.035), (0.12, 0.11, 0.025), STEW, name='Stew')]
    for dx, dy in ((0.03, -0.03), (0.08, 0.04)):
        o.append(ball((x + dx, y + dy, z + 0.065), (0.055, 0.04, 0.035), CHICK, name='Chicken'))
    o.append(mound(x - 0.11, y - 0.05, z))
    return o
GOODS = {'dovi': g_dovi}
DISHES = {'dish_sadza': dish_sadza, 'dish_muriwo': dish_muriwo, 'dish_mupunga': dish_mupunga, 'dish_huku': dish_huku}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
