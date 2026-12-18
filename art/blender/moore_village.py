# The Mooré town map (a Mossi town near Ouagadougou) (12/17): igbo_village.py with the Mossi look + places (moore_village_src.py).
#
#   blender -b -P art/blender/moore_village.py -- <repo>/public/world/moore <repo>/src/features/world/art/moore.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_mo-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import moore_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(moore_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
