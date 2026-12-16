# Yoruba food icons for cooking with Màámi (12/11, src/features/live/dishes.ts YORUBA): igbo_market_live.py's icon mode
# with new goods + dishes. Ingredients that are the same thing reuse the Igbo icons (copied by name, see COPY below).
#   ewedu  jute leaves (small bright leaves)      efo    ẹ̀fọ́ greens (big dark leaves)      iru    ìrú, fermented locust beans
#   elubo  èlùbọ́ yam flour (grey-brown)          ewa    peeled ground beans (paste)       ewe    ewé ẹ̀ran wrapping leaves
#   dish_amala  àmàlà + ẹ̀wẹ̀dú   dish_iyan  ìyán + ẹ̀fọ́ rírò   dish_moinmoin  mọ́ín-mọ́ín in its leaf   dish_eforiro  ẹ̀fọ́ rírò + àmàlà
#
#   blender -b -P art/blender/yoruba_food.py -- <repo>/public/world/yoruba/food 100
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
OUTD = os.path.abspath(argv[0]); PCT = argv[1] if len(argv) > 1 else '100'
os.makedirs(OUTD, exist_ok=True)
IG = os.path.join(os.path.dirname(OUTD), '..', 'igbo', 'food')
COPY = {'isu': 'ji', 'epo': 'mmanu', 'alubosa': 'yabasi', 'crayfish': 'ayiya', 'eran': 'anu', 'panla': 'okporoko', 'iyo': 'nnu', 'ata': 'ose'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(IG, old + '.webp'), os.path.join(OUTD, new + '.webp'))
NEW = r'''
EWEDU = mat('Ewedu', '#3f8a2a', 0.6); EWEDU2 = mat('Ewedu2', '#2f7022', 0.6)
EFO = mat('Efo', '#245a1c', 0.6); EFO2 = mat('Efo2', '#1e4a18', 0.6)
IRU = noisy('Iru', '#4a2e1a', '#2e1c10', scale=60, detail=6, rough=0.6)
ELUBO = noisy('Elubo', '#9a8a78', '#7e6e5e', scale=90, detail=8, rough=1.0)
PASTE = noisy('BeanPaste', '#e6d4ac', '#d8c296', scale=40, detail=4, rough=0.6)
EWE = mat('EweEran', '#4f8a32', 0.5)
AMALA = noisy('AmalaSwallow', '#6e4b34', '#5a3c28', scale=30, detail=4, rough=0.6)
IYAN = mat('Iyan', '#f5f1e6', 0.6)
EWEDUSOUP = noisy('EweduSoup', '#2f5a1e', '#244a18', scale=40, detail=5, rough=0.3)
EFOSOUP = noisy('EfoSoup', '#a8301a', '#2f6a22', scale=12, detail=4, rough=0.35)
MOIN = noisy('MoinMoin', '#e08a42', '#cc7436', scale=40, detail=4, rough=0.6)
def g_ewedu(x, y, z): return leaf_bunch(x, y, z, EWEDU, EWEDU2, 12, 0.85)
def g_efo(x, y, z):   return leaf_bunch(x, y, z, EFO, EFO2, 9, 1.3)
def g_iru(x, y, z):   return bowl(x, y, z, 0.12, 0.06) + heap(x, y, z + 0.06, IRU, 0.03, 12, 0.07, 0.8, 'Iru')
def g_elubo(x, y, z): return bowl(x, y, z, 0.17, 0.08, BASIN, BASIN) + [ball((x, y, z + 0.08), (0.155, 0.155, 0.07), ELUBO, name='EluboTop')]
def g_ewa(x, y, z):   return bowl(x, y, z, 0.16, 0.08) + [ball((x, y, z + 0.08), (0.145, 0.145, 0.05), PASTE, name='PasteTop')]
def g_ewe(x, y, z):
    o = []
    for k in range(3):
        l = ball((x - 0.06 + 0.06 * k, y + 0.02 * k, z + 0.01 + 0.012 * k), (0.2, 0.11, 0.008), EWE, name='EweLeaf')
        l.rotation_euler.z = -0.4 + 0.4 * k; o.append(l)
    return o
def dish_amala(x, y, z):
    return d_plate(x + 0.08, y + 0.02, z, 0.16) + [ball((x + 0.1, y + 0.03, z + 0.08), (0.1, 0.1, 0.075), AMALA, name='Amala')] + \
        d_soup(x - 0.12, y - 0.03, z, EWEDUSOUP, IRU)
def dish_iyan(x, y, z):
    return d_plate(x + 0.08, y + 0.02, z, 0.16) + [ball((x + 0.1, y + 0.03, z + 0.08), (0.1, 0.1, 0.08), IYAN, name='Iyan')] + \
        d_soup(x - 0.12, y - 0.03, z, EFOSOUP, EFO)
def dish_eforiro(x, y, z):
    return d_soup(x, y, z, EFOSOUP, EFO) + [ball((x + 0.04 * k - 0.04, y + 0.03 * (k % 2), z + 0.1), (0.03, 0.022, 0.015), MEAT, name='EfoMeat') for k in range(3)] + \
        d_plate(x + 0.17, y + 0.1, z, 0.09) + [ball((x + 0.17, y + 0.1, z + 0.05), (0.06, 0.06, 0.045), AMALA, name='Amala')]
def dish_moinmoin(x, y, z):
    o = d_plate(x, y, z, 0.2)
    l = ball((x + 0.02, y + 0.03, z + 0.03), (0.17, 0.1, 0.006), EWE, name='EweUnder'); l.rotation_euler.z = 0.3; o.append(l)
    for k in range(2):
        m = ball((x - 0.04 + 0.1 * k, y + 0.02 - 0.03 * k, z + 0.07), (0.075, 0.05, 0.04), MOIN, name='Moin'); m.rotation_euler.z = 0.3; o.append(m)
    return o
GOODS = {'ewedu': g_ewedu, 'efo': g_efo, 'iru': g_iru, 'elubo': g_elubo, 'ewa': g_ewa, 'ewe': g_ewe}
DISHES = {'dish_amala': dish_amala, 'dish_iyan': dish_iyan, 'dish_eforiro': dish_eforiro, 'dish_moinmoin': dish_moinmoin}
'''
path = os.path.join(HERE, 'igbo_market_live.py')
src = open(path, encoding='utf-8').read()
marker = '# ═══ items (12/11'
assert src.count(marker) == 1
src = src.replace(marker, NEW + marker, 1)
sys.argv = ['blender', '--', OUTD, PCT, '-', 'icons']
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
