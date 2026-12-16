# Wolof food icons for cooking with Yaay (12/16, src/features/live/dishes_wo.ts): igbo_market_live.py's icon mode with
# new goods + dishes. Ingredients that are the same thing reuse other languages' icons (copied by name, COPY).
#   gerte          groundnut paste in a bowl          limon     two green-yellow limes
#   dugub          a bowl of millet grains (for ceere)
#   dish_ceebujen  red broken rice with fish, carrot, cabbage and cassava on top
#   dish_yassa     chicken under golden onions beside white rice
#   dish_maafe     meat in orange groundnut stew beside white rice
#   dish_ceere     millet couscous in a bowl with soow (curdled milk)
#
#   blender -b -P art/blender/wolof_food.py -- <repo>/public/world/wolof/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(os.path.dirname(OUTD), '..')
COPY = {'ceeb': 'hausa/food/shinkafa', 'soble': 'igbo/food/yabasi', 'tamaate': 'igbo/food/tomato', 'diw': 'swahili/food/mafuta',
        'ginaar': 'igbo/food/okuko', 'yapp': 'hausa/food/nama', 'jen': 'chichewa/food/chambo'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
PASTE = noisy('Gerte', '#a8683a', '#8a5028', scale=50, detail=5, rough=0.45)
LIME = noisy('Limon', '#9cc23a', '#c8d84a', scale=30, detail=3, rough=0.35)
MILLET = noisy('Dugub', '#c8b48a', '#a8946a', scale=120, detail=6, rough=0.9)
RICE = noisy('WoRice', '#f4efe2', '#e6dcc6', scale=90, detail=5, rough=0.7)
REDRICE = noisy('RedRice', '#c8662a', '#a84e1e', scale=90, detail=5, rough=0.6)
ONION = noisy('YassaOnion', '#e2b25a', '#c8903a', scale=24, detail=4, rough=0.4)
CHICK = noisy('WoChicken', '#8a4a22', '#6a3416', scale=20, detail=4, rough=0.6)
MAAFE = noisy('Maafe', '#b0561c', '#8a3e14', scale=16, detail=4, rough=0.35)
MEAT = noisy('WoMeat', '#6a2e1a', '#4e2010', scale=20, detail=4, rough=0.6)
FISH = noisy('WoFish', '#6e7270', '#a9aaa0', scale=24, detail=5, rough=0.35)
CARROT = noisy('Carrot', '#e07a22', '#c8601a', scale=20, detail=3, rough=0.5)
CABBAGE = noisy('Cabbage', '#a8c87a', '#86a85a', scale=30, detail=4, rough=0.6)
CASSAVA = noisy('Cassava', '#efe6cc', '#d8ccaa', scale=30, detail=3, rough=0.6)
MILK = noisy('Soow', '#f6f2ea', '#e8e2d6', scale=20, detail=2, rough=0.3)
def g_gerte(x, y, z):
    return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.135, 0.135, 0.05), PASTE, name='Gerte')]
def g_limon(x, y, z):
    return [ball((x - 0.06, y, z + 0.06), (0.07, 0.065, 0.06), LIME, name='Lime'), ball((x + 0.07, y + 0.03, z + 0.055), (0.065, 0.06, 0.055), LIME, name='Lime')]
def g_dugub(x, y, z):
    return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.135, 0.135, 0.055), MILLET, name='Millet')]
def bed(x, y, z, m, r=0.1):
    return ball((x, y, z + 0.035), (r, r * 0.9, 0.035), m, name='Bed')
def dish_ceebujen(x, y, z):
    o = d_plate(x, y, z, 0.2) + [ball((x, y, z + 0.035), (0.17, 0.16, 0.035), REDRICE, name='Rice')]
    o.append(ball((x + 0.02, y + 0.01, z + 0.08), (0.09, 0.055, 0.03), FISH, name='Fish'))
    o.append(ball((x - 0.07, y - 0.07, z + 0.07), (0.045, 0.018, 0.018), CARROT, name='Carrot'))
    o.append(ball((x + 0.09, y - 0.07, z + 0.065), (0.045, 0.04, 0.025), CABBAGE, name='Cabbage'))
    o.append(ball((x - 0.08, y + 0.08, z + 0.065), (0.045, 0.025, 0.022), CASSAVA, name='Cassava'))
    return o
def dish_yassa(x, y, z):
    o = d_plate(x, y, z, 0.2) + [bed(x - 0.09, y - 0.03, z, RICE)]
    o.append(ball((x + 0.06, y + 0.01, z + 0.05), (0.06, 0.045, 0.035), CHICK, name='Chicken'))
    o.append(ball((x + 0.06, y + 0.01, z + 0.07), (0.1, 0.09, 0.025), ONION, name='Onions'))
    return o
def dish_maafe(x, y, z):
    o = d_plate(x, y, z, 0.2) + [bed(x - 0.09, y - 0.03, z, RICE), ball((x + 0.06, y, z + 0.035), (0.11, 0.1, 0.03), MAAFE, name='Maafe')]
    for dx, dy in ((0.03, -0.03), (0.09, 0.04)):
        o.append(ball((x + dx, y + dy, z + 0.06), (0.035, 0.03, 0.025), MEAT, name='Meat'))
    return o
def dish_ceere(x, y, z):
    o = bowl(x, y, z, 0.17, 0.09, BASIN, BASIN) + [ball((x, y, z + 0.085), (0.15, 0.15, 0.05), MILLET, name='Ceere')]
    o.append(ball((x + 0.03, y - 0.02, z + 0.12), (0.07, 0.06, 0.015), MILK, name='Soow'))
    return o
GOODS = {'gerte': g_gerte, 'limon': g_limon, 'dugub': g_dugub}
DISHES = {'dish_ceebujen': dish_ceebujen, 'dish_yassa': dish_yassa, 'dish_maafe': dish_maafe, 'dish_ceere': dish_ceere}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
