# Igbo lesson backdrops (12/07): an eye-level view across Igboland behind every lesson page.
#
#   blender -b -P art/blender/igbo_backdrops.py -- <out_dir> [percent]
#
# Writes (1600 x 700 at 100 %, WEBP, small):
#   far.webp            opaque: sky, the green rolling hills of the Udi-Nsukka plateau, oil palms,
#                       yam-mound farms and the red laterite road (shared by all stages)
#   stage_<1..7>.webp   transparent, with its own shadow: the stage's place in the foreground, built with
#                       the same village builders as the world map (square, obi, compound, shop, market,
#                       kitchen, festival), so the lesson page and the village match
# People (elder, woman, dancers, masquerade) are separate sprites from igbo_people.py, animated by CSS.
# Research notes: art/IGBO_RESEARCH.md
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else 'backdrops_out')
PERCENT = int(argv[1]) if len(argv) > 1 else 75      # 1200 x 525: plenty behind a lesson, a few dozen KB
os.makedirs(OUT, exist_ok=True)

src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]
sys.argv = ['blender', '--', OUT, os.path.join(OUT, '_unused.json'), str(PERCENT), 'none']
G = {'__name__': 'igbo_village_helpers'}
exec(src, G)

import bpy
from mathutils import Vector
scene = bpy.context.scene
M, use, link, ball, cyl, box, mat, tex_mat, mesh_obj = (G[k] for k in ('M', 'use', 'link', 'ball', 'cyl', 'box', 'mat', 'tex_mat', 'mesh_obj'))
# this view looks along +Y: right = +X, away from the camera = +Y
G['RIGHT'] = Vector((1, 0, 0)); G['BACK'] = Vector((0, 1, 0))
random.seed(5)

# ── Far layer ────────────────────────────────────────────────────────────────
use('Far')
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 200, 0))
GROUND = link(bpy.context.object, tex_mat('RedEarth', 'ground', ['#c98a58', '#b9764a', '#a58a55', '#7f8a48'], bump=0.2, rough=1.0))

forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)
haze = mat('HazeHill', '#8fb3a0', vary=0.06, scale=0.2)
for k in range(7):                                         # far hazy range, then nearer green hills
    ball((-90 + k * 32 + random.uniform(-8, 8), 230 + random.uniform(-15, 15), -6), (38, 24, 22 + random.uniform(-4, 8)), haze, sub=3)
for k in range(9):
    ball((-80 + k * 21 + random.uniform(-6, 6), 120 + random.uniform(-12, 12), -5), (24, 18, 11 + random.uniform(-3, 5)), forest, sub=3, lumpy=1.2)

road = tex_mat('Laterite', 'adobe', ['#b5603a', '#9c4f30'], scale=0.3, bump=0.15)
road_pts = []                                               # a gently winding laterite road into the hills
for k in range(40):
    t = k / 39; y = 4 + t * 150
    x = 2.2 * math.sin(t * 5.0) * t
    wdt = 2.4 * (1 - t) + 0.25
    road_pts += [(x - wdt, y, 0.02), (x + wdt, y, 0.02)]
mesh_obj('Road', road_pts, [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(39)], road)

for i in range(5):                                         # yam farms: mound rows with stakes, both sides of the road
    for j in range(9):
        for side in (-1, 1):
            x = side * (9 + j * 1.6); y = 26 + i * 2.2
            ball((x, y, 0.05), (0.55, 0.55, 0.42), M['mound'], sub=2)
            G['rod']((x, y, 0.3), (x + 0.1, y, 1.7), 0.03, M['wood'], verts=4)
            ball((x + 0.1, y, 1.5), (0.22, 0.22, 0.3), M['leaf'], sub=1)
for k in range(46):                                        # oil palms and round trees across the land
    x = random.uniform(-70, 70); y = random.uniform(14, 95)
    if abs(x) < 4 + y * 0.03:
        continue
    p = Vector((x, y, 0))
    if random.random() < 0.6:
        G['palm'](p, random.uniform(1.0, 1.5), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)))
    else:
        G['round_tree'](p, random.uniform(1.0, 1.6))
for x in (-14, -9.5, 10.5, 15):                            # near palms framing the view
    G['palm'](Vector((x, 9 + random.uniform(-1, 2), 0)), 1.35, (random.uniform(-0.25, 0.25), 0.1))
for k in range(6):                                         # a few homes along the road
    side = -1 if k % 2 else 1
    p = Vector((side * random.uniform(6, 12), 16 + k * 6, 0))
    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)

# ── Stage layers ─────────────────────────────────────────────────────────────
STAGES = [G['place_square'], G['place_obi'], G['place_compound'], G['place_shop'], G['place_market'], G['place_kitchen'], G['place_festival']]
SPOT = Vector((3.4, 3.2, 0))                               # the place sits right of centre; people stand left (CSS)
for i, fn in enumerate(STAGES):
    use(f'Stage{i + 1}')
    fn(SPOT + (Vector((0.6, 2.4, 0)) if fn is G['place_compound'] else Vector((0, 0, 0))))

# ── Camera, light, render ───────────────────────────────────────────────────
cd = bpy.data.cameras.new('Cam'); cd.lens = 30
cam = bpy.data.objects.new('BackCam', cd); scene.collection.objects.link(cam); scene.camera = cam
cam.location = (0, -9, 2.6)
cam.rotation_euler = (Vector((0, 14, 1.6)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
sun_d = bpy.data.lights.new('Sun', 'SUN'); sun_d.energy = 4.2; sun_d.angle = math.radians(3); sun_d.color = (1.0, 0.88, 0.72)
sun = bpy.data.objects.new('Sun', sun_d); scene.collection.objects.link(sun)
sun.rotation_euler = Vector((0.55, 0.45, -0.7)).to_track_quat('-Z', 'Y').to_euler()

w = bpy.data.worlds.new('Sky'); w.use_nodes = True; nt = w.node_tree
bg = nt.nodes['Background']; bg.inputs['Strength'].default_value = 1.0
tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ')
nt.links.new(tc.outputs['Window'], sep.inputs['Vector'])
ramp = nt.nodes.new('ShaderNodeValToRGB'); e = ramp.color_ramp.elements
e[0].position = 0.45; e[0].color = (*G['lin']('#fbe6cf'), 1)          # warm haze at the horizon
e[1].position = 1.0; e[1].color = (*G['lin']('#9fd0ea'), 1)           # clear blue up top
nt.links.new(sep.outputs['Y'], ramp.inputs['Fac'])
lp = nt.nodes.new('ShaderNodeLightPath')
mix = nt.nodes.new('ShaderNodeMixShader')
amb = nt.nodes.new('ShaderNodeBackground'); amb.inputs['Color'].default_value = (*G['lin']('#c9d6e6'), 1); amb.inputs['Strength'].default_value = 0.7
sky = nt.nodes.new('ShaderNodeBackground'); nt.links.new(ramp.outputs['Color'], sky.inputs['Color'])
nt.links.new(lp.outputs['Is Camera Ray'], mix.inputs['Fac'])
nt.links.new(amb.outputs['Background'], mix.inputs[1]); nt.links.new(sky.outputs['Background'], mix.inputs[2])
nt.links.new(mix.outputs['Shader'], nt.nodes['World Output'].inputs['Surface'])
scene.world = w
mist = bpy.data.materials  # (no volume: keep renders fast)

scene.render.engine = 'CYCLES'; scene.cycles.samples = 64; scene.cycles.use_denoising = True
scene.render.resolution_x, scene.render.resolution_y = 1600, 700
scene.render.resolution_percentage = PERCENT
scene.view_settings.view_transform = 'Standard'
scene.render.image_settings.file_format = 'WEBP'

FLAT = mat('CatcherFlat2', '#c98a58', vary=0)
EARTH = GROUND.data.materials[0]
def show(names, catch):
    for n, c in G['COLLS'].items():
        c.hide_render = n not in names
    # the ground stays visible in stage renders only as an invisible shadow catcher
    GROUND.hide_render = False
    GROUND.is_shadow_catcher = catch
    GROUND.data.materials[0] = FLAT if catch else EARTH
    for ob in G['COLLS']['Far'].objects:
        if ob is not GROUND:
            ob.hide_render = catch

def shot(path, transparent, quality):
    scene.render.film_transparent = transparent
    scene.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    scene.render.image_settings.quality = quality
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print('rendered', path, os.path.getsize(path) // 1024, 'KB')

show({'Far'}, False)
shot(os.path.join(OUT, 'far.webp'), False, 70)
for i in range(len(STAGES)):
    show({'Far', f'Stage{i + 1}'}, True)
    shot(os.path.join(OUT, f'stage_{i + 1}.webp'), True, 78)
print('done', OUT)
