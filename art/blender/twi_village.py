# The Twi town map (12/14): igbo_village.py with the Asante look + places (twi_village_src.py).
#
#   blender -b -P art/blender/twi_village.py -- <repo>/public/world/twi <repo>/src/features/world/art/twi.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_tw-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import twi_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(twi_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
