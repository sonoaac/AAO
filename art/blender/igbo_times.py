# The Igbo village road (igbo_backdrops.py "far" view) at four times of day, for the "What time is it?" scene
# (12/17 user: "do it in the scene, more scenes, not the repeating door / lamp"): a villager greets you
# (Ụtụtụ ọma / Ehihie ọma / Mgbede ọma / Ka chi foo) and you tap the village at the right time.
# Each picture shows the time plainly: the sun low on the left (morning), high and white (afternoon),
# low and orange on the right under a purple sky (evening), the moon and stars (night).
#
#   blender -b -P art/blender/igbo_times.py -- <repo>/public/world/<lang>/time [percent] [lang]
#   -> morning.webp, afternoon.webp, evening.webp, night.webp (1600 x 700 at 100 %)
import os, sys, math

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else 'times_out')
PERCENT = argv[1] if len(argv) > 1 else '60'
LANG = argv[2] if len(argv) > 2 else 'igbo'          # any language with an <lang>_backdrops.py: its own village, same four times
os.makedirs(OUT, exist_ok=True)

# build the backdrop scene, stop before it renders anything
if LANG == 'igbo':
    full = open(os.path.join(HERE, 'igbo_backdrops.py'), encoding='utf-8').read()
else:                                                 # <lang>_backdrops.py patches igbo_backdrops.py then execs it: take the patched source
    lp = os.path.join(HERE, f'{LANG}_backdrops.py')
    ltxt = open(lp, encoding='utf-8').read()
    cut = ltxt.rindex('exec(compile(src')
    NS = {'__name__': 'patch_only', '__file__': lp}
    exec(compile(ltxt[:cut], lp, 'exec'), NS)
    full = NS['src']
src = full.split("show({'Far'}, False)")[0]
sys.argv = ['blender', '--', OUT, PERCENT]
G = {'__name__': 'igbo_backdrops_helpers', '__file__': os.path.join(HERE, 'igbo_backdrops.py')}
exec(src, G)

import bpy
from mathutils import Vector
scene, sun, sun_d, amb, ramp, nt = G['scene'], G['sun'], G['sun_d'], G['amb'], G['ramp'], G['nt']
lin = G['G']['lin']          # the village helpers live one level down (igbo_backdrops.py runs igbo_village.py into its own G)
G['show']({'Far'}, False)

# ── sky disc (sun / moon) far down the road, inside the frame ───────────────
disc_m = bpy.data.materials.new('Disc'); disc_m.use_nodes = True
dn = disc_m.node_tree; dn.nodes.clear()
em = dn.nodes.new('ShaderNodeEmission'); out = dn.nodes.new('ShaderNodeOutputMaterial')
dn.links.new(em.outputs['Emission'], out.inputs['Surface'])
bpy.ops.mesh.primitive_uv_sphere_add(radius=6, location=(0, 150, 20), segments=48, ring_count=24)
disc = bpy.context.object; disc.data.materials.append(disc_m)
disc.visible_shadow = False
for p in ('visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_volume_scatter'):
    setattr(disc, p, False)

# ── stars: Voronoi dots in window space, only seen at night (mixed in by `stars`) ──
tc = nt.nodes.new('ShaderNodeTexCoord')
vor = nt.nodes.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 90
nt.links.new(tc.outputs['Window'], vor.inputs['Vector'])
dots = nt.nodes.new('ShaderNodeValToRGB'); de = dots.color_ramp.elements
dots.color_ramp.interpolation = 'CONSTANT'
de[0].position = 0.0; de[0].color = (1, 1, 1, 1); de[1].position = 0.035; de[1].color = (0, 0, 0, 1)
nt.links.new(vor.outputs['Distance'], dots.inputs['Fac'])
add = nt.nodes.new('ShaderNodeMixRGB'); add.blend_type = 'ADD'
nt.links.new(ramp.outputs['Color'], add.inputs['Color1']); nt.links.new(dots.outputs['Color'], add.inputs['Color2'])
sky_bg = next(l.to_node for l in ramp.outputs['Color'].links if l.to_node.type == 'BACKGROUND')
nt.links.new(add.outputs['Color'], sky_bg.inputs['Color'])

TIMES = {
    #           sun direction (from)      energy colour       sky low     sky high    ambient   amb str  disc at (x, z)  disc colour  disc str stars
    'morning':   ((-0.85, 0.35, 0.22), 3.2, '#ffc58a', '#ffd9b0', '#a9d3ee', '#d9c9c0', 0.55, (-58, 14), '#ffc04d', 2.2, 0),
    'afternoon': ((0.15, 0.25, 0.95), 4.6, '#fff4e4', '#eaf3f7', '#6fb6e6', '#cfe0f0', 0.8, (8, 30), '#fffbea', 9, 0),
    'evening':   ((0.85, 0.35, 0.16), 2.6, '#ff9a55', '#ff9c63', '#6a4c8f', '#b98c9a', 0.45, (50, 13), '#ff6a2a', 2.0, 0),
    'night':     ((-0.3, 0.5, 0.8), 0.35, '#9fb6ff', '#1d2b52', '#070d22', '#3a4a78', 0.22, (-40, 26), '#eef1ff', 3, 0.9),
}

for name, (d, energy, col, low, high, ambc, ambs, (dx, dz), dcol, dstr, stars) in TIMES.items():
    sun.rotation_euler = (-Vector(d)).to_track_quat('-Z', 'Y').to_euler()   # light travels away from where it comes from
    sun_d.energy = energy; sun_d.color = lin(col)
    e = ramp.color_ramp.elements
    e[0].color = (*lin(low), 1); e[1].color = (*lin(high), 1)
    amb.inputs['Color'].default_value = (*lin(ambc), 1); amb.inputs['Strength'].default_value = ambs
    de[0].color = (stars, stars, stars, 1)
    disc.location = (dx, 150, dz); em.inputs['Color'].default_value = (*lin(dcol), 1); em.inputs['Strength'].default_value = dstr
    G['shot'](os.path.join(OUT, f'{name}.webp'), False, 72)
print('done', OUT)
