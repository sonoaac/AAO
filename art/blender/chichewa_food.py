# Chichewa food icons for cooking with Amayi (12/15, src/features/live/dishes_ny.ts): igbo_market_live.py's icon mode with
# new goods + dishes. Ingredients that are the same thing reuse other languages' icons (copied by name, COPY).
#   nsinjiro       pounded groundnut flour in a bowl
#   chambo         a fresh Lake Malawi tilapia on a plate
#   dish_nsima     a white mound of nsima beside green ndiwo
#   dish_mpiru     mustard greens in groundnut sauce beside nsima
#   dish_chambo    a whole chambo in tomato stew beside nsima
#   dish_nkhuku    chicken pieces in tomato stew beside nsima
#
#   blender -b -P art/blender/chichewa_food.py -- <repo>/public/world/chichewa/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(os.path.dirname(OUTD), '..')
COPY = {'ufa': 'zulu/food/impuphu', 'mpiru': 'igbo/food/ugu', 'anyezi': 'igbo/food/yabasi', 'phwetekere': 'igbo/food/tomato',
        'mafuta': 'swahili/food/mafuta', 'nkhuku': 'igbo/food/okuko'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
NSJ = noisy('Nsinjiro', '#c8a070', '#a88050', scale=60, detail=6, rough=0.8)
NSIMA = noisy('Nsima', '#f6f2e4', '#e8e2cc', scale=40, detail=3, rough=0.55)
GREENS = noisy('Mpiru', '#3e6a2a', '#2f5420', scale=40, detail=6, rough=0.6)
GREENNSJ = noisy('MpiruNsj', '#5e5e2a', '#76603a', scale=30, detail=5, rough=0.5)
STEW = noisy('NyStew', '#b8401c', '#8a2e14', scale=16, detail=4, rough=0.35)
CHICK = noisy('NyChicken', '#8a4a22', '#6a3416', scale=20, detail=4, rough=0.6)
FISH = noisy('Chambo', '#6e7270', '#a9aaa0', scale=24, detail=5, rough=0.35)
FIN = noisy('ChamboFin', '#4e5450', '#6a6e66', scale=30, detail=3, rough=0.5)
EYE = noisy('ChamboEye', '#151515', '#2a2a2a', scale=10, detail=2, rough=0.2)
def fish(x, y, z, s=1.0, red=False):
    """A tilapia lying on its side: a deep oval body, a fan tail, a back fin and an eye."""
    o = [ball((x, y, z + 0.035 * s), (0.12 * s, 0.075 * s, 0.03 * s), FISH, name='Fish')]
    o.append(ball((x + 0.14 * s, y, z + 0.03 * s), (0.035 * s, 0.06 * s, 0.012 * s), FIN, name='Tail'))
    o.append(ball((x - 0.01 * s, y + 0.07 * s, z + 0.035 * s), (0.08 * s, 0.02 * s, 0.01 * s), FIN, name='BackFin'))
    o.append(ball((x - 0.085 * s, y + 0.015 * s, z + 0.06 * s), (0.012 * s, 0.012 * s, 0.008 * s), EYE, name='Eye'))
    return o
def g_chambo(x, y, z):
    return d_plate(x, y, z, 0.2) + fish(x, y, z + 0.01, 1.1)
def g_nsinjiro(x, y, z):
    return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.135, 0.135, 0.05), NSJ, name='Nsinjiro')]
def mound(x, y, z, r=0.085):
    return ball((x, y, z + 0.05), (r, r * 0.9, 0.06), NSIMA, name='Nsima')
def dish_nsima(x, y, z):
    return d_plate(x, y, z, 0.2) + [mound(x - 0.06, y, z, 0.1), ball((x + 0.1, y + 0.02, z + 0.03), (0.08, 0.07, 0.025), GREENS, name='Greens')]
def dish_mpiru(x, y, z):
    return d_plate(x, y, z, 0.2) + [ball((x + 0.05, y, z + 0.035), (0.11, 0.1, 0.03), GREENNSJ, name='Mpiru'), mound(x - 0.11, y - 0.04, z)]
def dish_chambo(x, y, z):
    o = d_plate(x, y, z, 0.2) + [ball((x + 0.04, y, z + 0.03), (0.13, 0.1, 0.02), STEW, name='Stew')]
    o += fish(x + 0.04, y + 0.01, z + 0.03, 0.85)
    o.append(mound(x - 0.11, y - 0.05, z))
    return o
def dish_nkhuku(x, y, z):
    o = d_plate(x, y, z, 0.2) + [ball((x + 0.05, y, z + 0.035), (0.12, 0.11, 0.025), STEW, name='Stew')]
    for dx, dy in ((0.03, -0.03), (0.08, 0.04)):
        o.append(ball((x + dx, y + dy, z + 0.065), (0.055, 0.04, 0.035), CHICK, name='Chicken'))
    o.append(mound(x - 0.11, y - 0.05, z))
    return o
GOODS = {'nsinjiro': g_nsinjiro, 'chambo': g_chambo}
DISHES = {'dish_nsima': dish_nsima, 'dish_mpiru': dish_mpiru, 'dish_chambo': dish_chambo, 'dish_nkhuku': dish_nkhuku}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
