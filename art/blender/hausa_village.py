# The Hausa city map (12/13): igbo_village.py with the Kano look + places (hausa_village_src.py).
#
#   blender -b -P art/blender/hausa_village.py -- <repo>/public/world/hausa <repo>/src/features/world/art/hausa.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_ha-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hausa_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(hausa_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
