# The Amharic town map (an Ethiopian highland town) (12/18): igbo_village.py with the highland look + places (amharic_village_src.py).
#
#   blender -b -P art/blender/amharic_village.py -- <repo>/public/world/amharic <repo>/src/features/world/art/amharic.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_am-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import amharic_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(amharic_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
