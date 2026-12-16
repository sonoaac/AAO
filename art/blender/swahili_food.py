# Swahili food icons for cooking with Mama (12/13, src/features/live/dishes_sw.ts): igbo_market_live.py's icon mode with
# new goods + dishes. Ingredients that are the same thing reuse the Igbo / Yoruba icons (copied by name, see COPY).
#   muhogo   cassava roots (brown bark, white ends)     nazi     coconuts, one cut open
#   tui      coconut milk in a bowl                      unga     wheat flour in a bowl
#   dish_muhogo   boiled cassava with a little pepper     dish_wali      white coconut rice + a fish
#   dish_mandazi  golden mandazi triangles on a plate     dish_maharage  red beans in coconut sauce + chapati
#
#   blender -b -P art/blender/swahili_food.py -- <repo>/public/world/swahili/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(os.path.dirname(OUTD), '..')
COPY = {'mchele': 'igbo/food/osikapa', 'maharage': 'yoruba/food/ewa', 'mafuta': 'igbo/food/mmanu', 'kitunguu': 'igbo/food/yabasi',
        'chumvi': 'igbo/food/nnu', 'pilipili': 'igbo/food/ose'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
CASSAVA = noisy('CassavaBark', '#7a5232', '#5e3c22', scale=40, detail=6, rough=0.9)
CASSIN = mat('CassavaIn', '#f4efe0', 0.6)
HUSK = noisy('CoconutHusk', '#6b4a2a', '#4e3420', scale=60, detail=8, rough=1.0)
COCOIN = mat('CoconutIn', '#faf7ee', 0.4)
MILK = mat('CoconutMilk', '#f5f0e2', 0.25)
FLOUR = noisy('Flour', '#f2ede0', '#e6dfcc', scale=60, detail=4, rough=1.0)
WALI = noisy('Wali', '#f4efe2', '#e8e0cc', scale=80, detail=6, rough=0.7)
FISH = noisy('Fish', '#9a8a6a', '#6e6046', scale=20, detail=4, rough=0.4)
MANDAZI = noisy('Mandazi', '#c98a3a', '#a8682a', scale=22, detail=5, rough=0.55)
BEANSAUCE = noisy('MaharageSauce', '#d9c39a', '#c9ac80', scale=20, detail=4, rough=0.35)
BEAN = mat('RedBean', '#7a2a22', 0.4)
CHAPATI = noisy('Chapati', '#e2bf7e', '#b88a4a', scale=14, detail=5, rough=0.6)
def root(x, y, z, a, L=0.2):
    ob = cyl((x, y, z + 0.035), 0.035, L, CASSAVA, verts=12, name='Cassava')
    ob.rotation_euler = (0, math.radians(90), a)
    return [ob, ball((x + math.cos(a) * L / 2, y + math.sin(a) * L / 2, z + 0.035), (0.006, 0.03, 0.03), CASSIN, name='CassEnd')]
def g_muhogo(x, y, z):  return root(x - 0.04, y, z, 0.3) + root(x + 0.04, y + 0.02, z, -0.2) + root(x, y - 0.05, z + 0.05, 0.05)
def g_nazi(x, y, z):
    return [ball((x - 0.07, y + 0.03, z + 0.08), (0.08, 0.08, 0.08), HUSK, name='Coconut'),
            cyl((x + 0.08, y - 0.02, z + 0.04), 0.075, 0.08, HUSK, verts=20, name='HalfCoco'),
            cyl((x + 0.08, y - 0.02, z + 0.081), 0.062, 0.004, COCOIN, verts=20, name='CocoFlesh')]
def g_tui(x, y, z):  return bowl(x, y, z, 0.15, 0.08) + [cyl((x, y, z + 0.09), 0.15, 0.006, MILK, verts=32, name='Milk')]
def g_unga(x, y, z): return bowl(x, y, z, 0.15, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.14, 0.14, 0.06), FLOUR, name='Flour')]
def dish_muhogo(x, y, z):
    o = d_plate(x, y, z, 0.2)
    for k, a in enumerate((0.4, -0.3, 1.2)):
        ob = cyl((x - 0.06 + 0.06 * k, y - 0.04 + 0.04 * k, z + 0.07), 0.042, 0.15, mat('BoiledCassava', '#eedb9e', 0.55), verts=10, name='Boiled'); ob.rotation_euler = (0, math.radians(90), a); o.append(ob)
    return o + [ball((x + 0.1, y - 0.08, z + 0.035), (0.03, 0.03, 0.015), mat('PepperSauce', '#b8321e', 0.4), name='Pili')]
def dish_wali(x, y, z):
    o = d_plate(x, y, z, 0.2) + [ball((x - 0.04, y, z + 0.06), (0.12, 0.11, 0.05), WALI, name='Wali')]
    f = ball((x + 0.09, y - 0.02, z + 0.045), (0.09, 0.035, 0.022), FISH, name='Fish'); f.rotation_euler = (0, 0, 0.5); o.append(f)
    return o
def dish_mandazi(x, y, z):
    o = d_plate(x, y, z, 0.2)
    for k, (dx, dy) in enumerate(((-0.07, -0.03), (0.06, -0.05), (-0.01, 0.07), (0.08, 0.05), (0.0, 0.0))):
        ob = cyl((x + dx, y + dy, z + 0.05 + (0.03 if k == 4 else 0)), 0.065, 0.045, MANDAZI, verts=3, name='Mandazi'); ob.rotation_euler = (0, 0, k * 0.7); o.append(ob)
    return o
def dish_maharage(x, y, z):
    o = d_soup(x - 0.06, y, z, BEANSAUCE, BEAN)
    o += d_plate(x + 0.13, y + 0.08, z, 0.11) + [cyl((x + 0.13, y + 0.08, z + 0.035), 0.09, 0.012, CHAPATI, verts=24, name='Chapati')]
    return o
GOODS = {'muhogo': g_muhogo, 'nazi': g_nazi, 'tui': g_tui, 'unga': g_unga}
DISHES = {'dish_muhogo': dish_muhogo, 'dish_wali': dish_wali, 'dish_mandazi': dish_mandazi, 'dish_maharage': dish_maharage}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
