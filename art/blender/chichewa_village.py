# The Chichewa town map (a lakeshore village near Salima) (12/15): igbo_village.py with the Malawi look + places (chichewa_village_src.py).
#
#   blender -b -P art/blender/chichewa_village.py -- <repo>/public/world/chichewa <repo>/src/features/world/art/chichewa.json [percent] [all|ground|<place id>]
#
# Writes ground.webp + place_ny-<id>.webp and the layout JSON (same shape as igbo.json).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import chichewa_village_src
path = os.path.join(HERE, 'igbo_village.py')
exec(compile(chichewa_village_src.source(), path, 'exec'), {'__name__': '__main__', '__file__': path})
