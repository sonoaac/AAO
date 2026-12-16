# The Wolof town map (a Dakar neighbourhood) (12/16): igbo_village.py with the Senegal look + places (wolof_village_src.py).
#
#   blender -b -P art/blender/wolof_village.py -- <repo>/public/world/wolof <repo>/src/features/world/art/wolof.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_wo-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wolof_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(wolof_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
