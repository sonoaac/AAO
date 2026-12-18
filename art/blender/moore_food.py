# Mooré food icons for cooking with Ma (12/17, src/features/live/dishes_mo.ts). Every food here is the same thing another
# language already has a render of, so the icons are copied by name (no new render):
#   zom (flour) = Swahili unga, kaam (oil) = Wolof diw, albasle (onion) = Wolof soble, bɛnga (beans) = Hausa wake,
#   toe-neega (dried baobab-leaf powder) = Hausa kuka, yamsem (salt) = Hausa gishiri
#   dish_sagbo = Shona sadza (stiff white porridge), dish_zeedo = Hausa tuwo + miyan kuka (tô with baobab-leaf sauce),
#   dish_samsa = Hausa kosai (bean fritters), dish_benga = Lingala madesu (beans)
#
#   python art/blender/moore_food.py <repo>/public/world/moore/food      (plain Python, no Blender)
import os, sys, shutil
OUTD = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'public/world/moore/food')
os.makedirs(OUTD, exist_ok=True)
WORLD = os.path.join(OUTD, '..', '..')
COPY = {'zom': 'swahili/food/unga', 'kaam': 'wolof/food/diw', 'albasle': 'wolof/food/soble', 'benga': 'hausa/food/wake',
        'toeneega': 'hausa/food/kuka', 'yamsem': 'hausa/food/gishiri',
        'dish_sagbo': 'shona/food/dish_sadza', 'dish_zeedo': 'hausa/food/dish_kuka', 'dish_samsa': 'hausa/food/dish_kosai',
        'dish_benga': 'lingala/food/dish_madesu'}
for new, old in COPY.items():
    shutil.copyfile(os.path.join(WORLD, old + '.webp'), os.path.join(OUTD, new + '.webp'))
print('copied', len(COPY), 'icons to', OUTD)
