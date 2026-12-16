# The Yoruba town map (12/11): igbo_village.py with the Yoruba look + places (yoruba_village_src.py).
#
#   blender -b -P art/blender/yoruba_village.py -- <repo>/public/world/yoruba <repo>/src/features/world/art/yoruba.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_yo-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import yoruba_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(yoruba_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
