# The Zulu town map (12/14): igbo_village.py with the KwaZulu-Natal look + places (zulu_village_src.py).
#
#   blender -b -P art/blender/zulu_village.py -- <repo>/public/world/zulu <repo>/src/features/world/art/zulu.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_zu-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import zulu_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(zulu_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
