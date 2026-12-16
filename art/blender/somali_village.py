# The Somali town map (a Marka-style coast town) (12/16): igbo_village.py with the Somali look + places (somali_village_src.py).
#
#   blender -b -P art/blender/somali_village.py -- <repo>/public/world/somali <repo>/src/features/world/art/somali.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_so-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import somali_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(somali_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
