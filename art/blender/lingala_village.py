# The Lingala town map (Kinshasa quarter) (12/14): igbo_village.py with the Kinshasa look + places (lingala_village_src.py).
#
#   blender -b -P art/blender/lingala_village.py -- <repo>/public/world/lingala <repo>/src/features/world/art/lingala.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_ln-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lingala_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(lingala_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
