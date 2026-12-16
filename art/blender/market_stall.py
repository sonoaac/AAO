# The village market stall (Ahịa) for the character wardrobe shop (user 12/08 "add the market stall in the village").
#
#   blender -b -P art/blender/market_stall.py -- <out_dir>
#
# Two transparent layers with the same camera, so the trader (a character-kit avatar drawn by the app) stands
# between them: stall_back.png (posts, ankara awning, cloth wall, hats / beads hanging) and stall_front.png
# (the wooden table with folded cloth, beads, a calabash of cowries). Then: python art/avatar_hd.py
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else 'stall_out')
SRC = open(os.path.join(HERE, 'region_characters.py'), encoding='utf-8').read()
HELPERS = SRC.split('# ── The five characters')[0]


def fresh():
    sys.argv = ['blender', '--', OUT, '100', 'stand']
    g = {'__name__': 'stall_helpers'}
    exec(HELPERS, g)
    return g


def box(g, c, s, m, bevel=0.01):
    import bpy
    bpy.ops.mesh.primitive_cube_add(size=1, location=c)
    ob = bpy.context.object; ob.scale = s
    g['link'](ob, m, 0, smooth=False)
    if bevel:
        b = ob.modifiers.new('B', 'BEVEL'); b.width = bevel; b.segments = 2
    return ob


def back(g):
    wood = g['mat']('Wood', '#7a4a26', rough=0.7)
    dark = g['mat']('WoodD', '#5a341c', rough=0.75)
    for x in (-0.95, 0.95):
        for y in (-0.35, 0.45):
            box(g, (x, y, 1.05), (0.07, 0.07, 2.1), wood if y < 0 else dark)
    awn = g['print_mat']('Awning', 'stripes', ['#c8312b', '#f2b632', '#1f8a4c', '#f2b632'], scale=4.5)
    roof = box(g, (0, 0.05, 2.18), (2.3, 1.15, 0.06), awn, 0.0); roof.rotation_euler = (math.radians(22), 0, 0)   # front edge down: the stripes face the camera
    for k in range(9):                                                   # scalloped awning edge
        g['ball']((-1.0 + k * 0.25, -0.58, 1.96), (0.13, 0.03, 0.08), awn, sub=1)
    wall = g['print_mat']('ClothWall', 'kitenge', ['#24386e', '#2c447f', '#24386e', '#3a5592'], scale=2.2)   # calm indigo, so the trader reads
    box(g, (0, 0.47, 1.25), (1.85, 0.03, 1.5), wall, 0.0)
    rail = g['mat']('Rail', '#4a2f1c', rough=0.6)
    g['tube']((-0.95, 0.4, 1.82), (0.95, 0.4, 1.82), 0.02, 0.02, rail, verts=8, sub=0)
    # hanging goods: a red cap, a straw hat, bead strings, a folded george
    g['lathe']([(0.0, 0.16), (0.11, 0.16), (0.12, 0.1), (0.12, 0.0), (0.0, 0.0)], g['mat']('Red', '#b3121f', rough=0.8, sheen=0.4), (-0.62, 0.36, 1.56), name='Cap')
    straw = g['print_mat']('Straw', 'kitenge', ['#d8b86a', '#b8924a', '#e6cf96'], scale=30)
    g['lathe']([(0.0, 0.26), (0.05, 0.22), (0.14, 0.06), (0.25, 0.02), (0.26, 0.0), (0.0, 0.0)], straw, (0.6, 0.36, 1.45), name='Hat')
    for k, col in enumerate(['#d2462f', '#f3ecd9', '#f6c21c', '#1f8a4c']):
        x = -0.2 + k * 0.13
        for j in range(9):
            g['ball']((x + 0.03 * math.sin(j), 0.38, 1.8 - j * 0.06), (0.022,) * 3, g['mat']('B' + col, col, rough=0.3), sub=1)
    


def front(g):
    wood = g['mat']('Wood', '#7a4a26', rough=0.7)
    top = g['mat']('TableTop', '#8a5a30', rough=0.6)
    box(g, (0, -0.42, 0.42), (2.0, 0.5, 0.84), wood, 0.02)              # table
    box(g, (0, -0.42, 0.86), (2.08, 0.58, 0.05), top, 0.01)
    for k in range(5):                                                   # plank lines on the front
        box(g, (-0.8 + k * 0.4, -0.675, 0.42), (0.02, 0.01, 0.8), g['mat']('Plank', '#5a341c'), 0.0)
    for i, cols in enumerate((['#e0218a', '#f2b632', '#1f5fb8'], ['#1f6b4a', '#f2b632', '#c2412b'], ['#16110f', '#b8202a', '#d9a520'], ['#1d2c5e', '#e8ecf4', '#3a5a9a'])):
        m = g['print_mat'](f'Fold{i}', 'ankara' if i < 2 else 'stripes', cols, scale=8)
        for j in range(3 - i % 2):                                      # stacks of folded cloth
            box(g, (-0.75 + i * 0.32, -0.42, 0.92 + j * 0.07), (0.26, 0.3, 0.06), m, 0.01)
    cal = g['mat']('Calabash', '#c8963e', rough=0.5)
    g['lathe']([(0.0, 0.0), (0.12, 0.02), (0.17, 0.08), (0.16, 0.14), (0.0, 0.14)], cal, (0.62, -0.42, 0.885), name='Calabash')
    for k in range(12):                                                  # cowries in the calabash
        a = k * 2.4; r = 0.04 + 0.035 * (k % 3)
        g['ball']((0.62 + r * math.cos(a), -0.42 + r * math.sin(a), 1.03), (0.022, 0.015, 0.012), g['mat']('Cowrie', '#f3ecd9', rough=0.3), sub=1)
    for k, col in enumerate(['#d2462f', '#f6c21c']):
        for j in range(10):                                              # bead strings lying on the table
            g['ball']((0.86 + 0.012 * j, -0.6 + 0.03 * j + k * 0.07, 0.905), (0.018,) * 3, g['mat']('TB' + col, col, rough=0.3), sub=1)


def render(name):
    import bpy
    from mathutils import Vector
    sc = bpy.context.scene
    def area(n, loc, e, size, col):
        d = bpy.data.lights.new(n, 'AREA'); d.energy = e; d.size = size; d.color = col
        ob = bpy.data.objects.new(n, d); sc.collection.objects.link(ob); ob.location = loc
        ob.rotation_euler = (Vector((0, 0, 1.0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    area('Key', (-2.5, -3.5, 3.5), 650, 3, (1.0, 0.92, 0.82))
    area('Fill', (3, -3, 2), 260, 4, (1.0, 0.93, 0.88))
    area('Rim', (0, 3, 3), 300, 2, (1.0, 0.9, 0.8))
    w = bpy.data.worlds.new('W'); w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.35
    sc.world = w
    cd = bpy.data.cameras.new('Cam'); cd.type = 'ORTHO'; cd.ortho_scale = 2.95
    cam = bpy.data.objects.new('Cam', cd); sc.collection.objects.link(cam); sc.camera = cam
    target = Vector((0, 0, 1.2)); e = math.radians(10)
    cam.location = target + Vector((0, -math.cos(e), math.sin(e))) * 8
    cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 48; sc.cycles.use_denoising = True
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
        for d in prefs.devices:
            d.use = True
        sc.cycles.device = 'GPU'
    except Exception:
        pass
    sc.view_settings.view_transform = 'Standard'
    sc.render.film_transparent = True
    sc.render.resolution_x, sc.render.resolution_y = 480, 480
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    os.makedirs(os.path.join(OUT, 'stall'), exist_ok=True)
    sc.render.filepath = os.path.join(OUT, 'stall', name + '.png')
    bpy.ops.render.render(write_still=True)
    print('layer', name)


g = fresh(); back(g); render('stall_back')
g = fresh(); front(g); render('stall_front')
print('done', OUT)
