# The Swahili town map (12/13): igbo_village.py with the Lamu coast look + places (swahili_village_src.py).
#
#   blender -b -P art/blender/swahili_village.py -- <repo>/public/world/swahili <repo>/src/features/world/art/swahili.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_sw-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import swahili_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(swahili_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
