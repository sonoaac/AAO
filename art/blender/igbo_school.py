# The classroom act-scene (user 12/08: "if school: point at the chalk board, erase the chalk board, stand up, sit,
# take your bag; animate the user's char walking to the bag"). The PLAYER'S OWN CHARACTER acts here (avatar
# layers drawn by the app), so the room is rendered as separate layers with one camera:
#   school.webp        the room: back wall + chalkboard, teacher's table, back-row desks, your bench
#   school_desk.webp   your desk only (transparent): drawn IN FRONT of your character, so lowering the
#                      character behind it reads as sitting down
#   school_bag / school_duster / school_chalk / school_bookc / school_booko .webp   props (transparent), moved by the app
# + src/features/lessons/art/act_school.json: tap boxes, where your character stands (feet point + height %),
#   the board's writing area, the teacher's spot.
#
#   blender -b -P art/blender/igbo_school.py -- <out_dir> <percent> <json_path>
import sys, os, math, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT_DIR = os.path.abspath(_a[0] if _a else 'school_out')
SCHOOL_JSON = os.path.abspath(_a[2]) if len(_a) > 2 else None
sys.argv = ['blender', '--', OUT_DIR, _a[1] if len(_a) > 1 else '100', 'none']
exec(open(os.path.join(HERE, 'igbo_places.py'), encoding='utf-8').read().split('# ── shared palette')[0])
random.seed(5)

# ── materials ────────────────────────────────────────────────────────────────
FLOOR = noisy('Cement', '#b9ab94', '#a89a82', scale=40, detail=3, rough=0.85)
WALL = noisy('Plaster', '#efe3c6', '#e4d6b4', scale=8, detail=2, rough=0.9)
DADO = mat('Dado', '#3f8a6a', 0.8)                         # the green lower half of the wall
BOARD = noisy('Board', '#22322a', '#2a3c33', scale=14, detail=4, rough=0.95)
FRAME = noisy('Frame', '#6a4226', '#7b4e2e', scale=30, rough=0.55)
DESK = noisy('DeskWood', '#8a5a33', '#9c6a3e', scale=26, rough=0.55)
DESKD = noisy('DeskDark', '#5e3a22', '#6e4529', scale=26, rough=0.6)
METAL = mat('Metal', '#3a3d40', 0.4, metal=0.6)
BAGM = mat('Bag', '#c0272d', 0.75)
BAG2 = mat('BagFlap', '#8e1c22', 0.75)
STRAP = mat('Strap', '#2b2b30', 0.7)
FELT = mat('DusterFelt', '#e8e2d6', 0.95)
CHALK = mat('Chalk', '#f6f3ec', 0.9)
BOOKC = mat('BookCover', '#2b5aa8', 0.6)
PAGE = mat('Page', '#f4efe2', 0.9)
GLASS = mat('Sky', '#9cc4e4', 0.4, emit=0.35, emit_hex='#a8cde8')
OUTSIDE = mat('Outside', '#8fbf6a', 0.6, emit=0.35, emit_hex='#9ccf74')

# ── the room (back layer) ────────────────────────────────────────────────────
W = 7.4
plane((0, 1.2, 0), W, 6, FLOOR, name='Floor')
box((0, 3.05, 1.6), (W, 0.1, 3.2), WALL, bevel=0, name='BackWall')
box((0, 2.995, 0.5), (W, 0.02, 1.0), DADO, bevel=0, name='Dado')
for x in (-W / 2, W / 2):
    box((x, 1.2, 1.6), (0.1, 6, 3.2), WALL, bevel=0, name='SideWall')
BX0, BX1, BZ0, BZ1 = -1.75, 0.95, 1.05, 2.25                  # chalkboard
box(((BX0 + BX1) / 2, 2.985, (BZ0 + BZ1) / 2), (BX1 - BX0, 0.02, BZ1 - BZ0), BOARD, bevel=0, name='Board')
for (cx, cz, sx, sz) in (((BX0 + BX1) / 2, BZ1 + 0.04, BX1 - BX0 + 0.16, 0.08), ((BX0 + BX1) / 2, BZ0 - 0.04, BX1 - BX0 + 0.16, 0.08),
                         (BX0 - 0.04, (BZ0 + BZ1) / 2, 0.08, BZ1 - BZ0), (BX1 + 0.04, (BZ0 + BZ1) / 2, 0.08, BZ1 - BZ0)):
    box((cx, 2.96, cz), (sx, 0.05, sz), FRAME, name='BoardFrame')
box(((BX0 + BX1) / 2, 2.9, BZ0 - 0.09), (BX1 - BX0, 0.12, 0.03), FRAME, name='Ledge')
# window with louvres on the right of the back wall, door opening on the left
box((2.55, 2.99, 1.75), (1.3, 0.03, 1.1), GLASS, bevel=0, name='Window')
for k in range(6):
    box((2.55, 2.94, 1.3 + k * 0.18), (1.3, 0.07, 0.04), FRAME, bevel=0, rot=(math.radians(35), 0, 0), name='Louvre')
box((-2.85, 2.99, 1.05), (0.95, 0.03, 2.1), OUTSIDE, bevel=0, name='Doorway')
for (cx, sx, cz, sz) in ((-3.35, 0.06, 1.08, 2.16), (-2.35, 0.06, 1.08, 2.16), (-2.85, 1.06, 2.15, 0.06)):
    box((cx, 2.96, cz), (sx, 0.06, sz), FRAME, name='DoorFrame')
# a little alphabet strip above the board and a clock
for k in range(9):
    box((BX0 + 0.15 + k * 0.3, 2.99, 2.55), (0.22, 0.01, 0.22), mat(f'Card{k % 4}', ['#e3b21f', '#d3262c', '#2b5aa8', '#2e8b57'][k % 4], 0.8), bevel=0, name='Card')
cyl((1.65, 2.99, 2.55), 0.17, 0.03, mat('Clock', '#f4efe2', 0.6), name='Clock')

# the teacher's table (right of the board)
TX, TY, TH = 1.75, 2.05, 0.78
box((TX, TY, TH), (1.2, 0.6, 0.05), DESKD, name='TableTop')
for dx in (-0.55, 0.55):
    for dy in (-0.25, 0.25):
        box((TX + dx, TY + dy, TH / 2), (0.05, 0.05, TH), DESKD, bevel=0.004, name='TableLeg')

def school_desk(x, y, top=0.7, w=1.3, d=0.48, wood=DESK, name='Desk'):
    """A wooden pupils' desk on a metal frame."""
    objs = [box((x, y, top), (w, d, 0.05), wood, name=name + 'Top'),
            box((x, y - d / 2 + 0.02, (top + 0.06) / 2), (w, 0.03, top - 0.06), wood, bevel=0, name=name + 'Front')]   # modesty panel on the camera side
    for dx in (-w / 2 + 0.06, w / 2 - 0.06):
        objs.append(box((x + dx, y, top / 2), (0.04, d - 0.06, top), METAL, bevel=0, name=name + 'Leg'))
    return objs

def bench(x, y, h=0.42, w=1.3):
    objs = [box((x, y, h), (w, 0.32, 0.05), DESK, name='BenchTop')]
    for dx in (-w / 2 + 0.06, w / 2 - 0.06):
        objs.append(box((x + dx, y, h / 2), (0.04, 0.26, h), METAL, bevel=0, name='BenchLeg'))
    return objs

# back row (empty), part of the room
back_desks = []
for x in (-1.9, 1.3):
    back_desks += school_desk(x, 1.35, wood=DESK, name='BackDesk')
    bench(x, 1.72)
# YOUR desk (front layer) + your bench (room)
DX, DY, DTOP = -0.35, 0.25, 0.7
my_bench = bench(DX, 0.66)
my_desk = school_desk(DX, DY, top=DTOP, wood=DESK, name='MyDesk')

# ── props (each its own layer) ───────────────────────────────────────────────
def bag_at(x, y):
    o = [box((x, y, 0.22), (0.38, 0.16, 0.44), BAGM, bevel=0.04, name='BagBody'),
         box((x, y - 0.085, 0.3), (0.38, 0.02, 0.24), BAG2, bevel=0.02, name='BagFlap'),
         box((x, y - 0.1, 0.13), (0.24, 0.04, 0.14), BAG2, bevel=0.02, name='BagPocket')]
    bpy.ops.mesh.primitive_torus_add(location=(x, y, 0.46), major_radius=0.08, minor_radius=0.015, rotation=(math.radians(90), 0, 0))
    t = bpy.context.object; link(t, STRAP); o.append(t)
    return o

BAGX, BAGY = 2.2, 0.55
bag = bag_at(BAGX, BAGY)
DUX, CHX = TX - 0.3, TX + 0.25
duster = [box((DUX, TY - 0.1, TH + 0.06), (0.26, 0.1, 0.06), DESKD, name='DusterBack'),
          box((DUX, TY - 0.1, TH + 0.025), (0.26, 0.1, 0.025), FELT, bevel=0.005, name='DusterFelt')]
chalk = [box((CHX + k * 0.05, TY - 0.15 + (k % 2) * 0.04, TH + 0.035), (0.09, 0.02, 0.02), CHALK, bevel=0.005, name='ChalkStick', rot=(0, 0, 0.3 * (k - 1)))
         for k in range(3)]
chalk.append(box((CHX + 0.05, TY + 0.05, TH + 0.07), (0.16, 0.1, 0.11), mat('ChalkBox', '#e3b21f', 0.7), name='ChalkBox'))
BKX, BKY = DX + 0.25, DY - 0.05
bookc = [box((BKX, BKY, DTOP + 0.045), (0.24, 0.32, 0.04), BOOKC, bevel=0.006, name='BookClosed')]
bookc.append(box((BKX + 0.005, BKY, DTOP + 0.045), (0.22, 0.31, 0.03), PAGE, bevel=0, name='BookPagesEdge'))
booko = [box((BKX - 0.125, BKY, DTOP + 0.035), (0.25, 0.32, 0.02), PAGE, bevel=0.004, name='BookL', rot=(0, math.radians(-4), 0)),
         box((BKX + 0.125, BKY, DTOP + 0.035), (0.25, 0.32, 0.02), PAGE, bevel=0.004, name='BookR', rot=(0, math.radians(4), 0)),
         box((BKX, BKY, DTOP + 0.027), (0.53, 0.34, 0.012), BOOKC, bevel=0, name='BookCoverOpen')]
for k in range(5):                                                   # lines of writing on the open pages
    for s in (-1, 1):
        box((BKX + s * 0.125, BKY - 0.1 + k * 0.05, DTOP + 0.047), (0.17, 0.008, 0.002), mat('Ink', '#3a3f6a', 0.8), bevel=0, name='Line')

# ── light + camera ───────────────────────────────────────────────────────────
daylight(0.9, '#d8e4ee', 0.45)
for (n, loc, e, size) in (('Fill', (0.0, -3.0, 2.6), 200, 5), ('Win', (2.6, 2.2, 2.0), 60, 1.5), ('Top', (0, 1.2, 3.1), 90, 4)):
    ld = bpy.data.lights.new(n, 'AREA'); ld.energy = e; ld.size = size; ld.color = (1.0, 0.95, 0.88)
    lo = bpy.data.objects.new(n, ld); scene.collection.objects.link(lo); lo.location = loc
    lo.rotation_euler = (Vector((0, 1.4, 0.8)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
cam = camera((0.0, -3.6, 1.75), (0.0, 1.6, 1.05), 30)
setup_render(960, 600, 64)

# ── layout data for the app ──────────────────────────────────────────────────
KID = 1.45                                                            # your character's height (m) in the room
def feet(x, y):
    return figure_at(cam, x, y, KID)

out = {
    'w': 960, 'h': 600,
    'teacher': figure_at(cam, -2.35, 2.3, 1.7),
    'stand': {                                                         # where your character stands for each action
        'seat': feet(DX - 0.1, 0.62),
        'board': feet(-0.15, 2.45),
        'table': feet(TX - 0.15, 1.55),
        'bag': feet(BAGX - 0.42, BAGY + 0.05),
    },
    'spots': {                                                         # tap boxes (%)
        'board': boxpct(cam, cuboid(BX0, BX1, 2.95, 3.0, BZ0, BZ1)),
        'duster': boxpct(cam, cuboid(DUX - 0.2, DUX + 0.2, TY - 0.2, TY + 0.05, TH, TH + 0.2)),
        'chalk': boxpct(cam, cuboid(CHX - 0.12, CHX + 0.25, TY - 0.2, TY + 0.1, TH, TH + 0.22)),
        'bag': boxpct(cam, cuboid(BAGX - 0.25, BAGX + 0.25, BAGY - 0.1, BAGY + 0.1, 0, 0.55)),
        'book': boxpct(cam, cuboid(BKX - 0.2, BKX + 0.2, BKY - 0.2, BKY + 0.2, DTOP, DTOP + 0.15)),
        'bench': boxpct(cam, cuboid(DX - 0.65, DX - 0.05, 0.5, 0.82, 0.0, 0.47)),
    },
    'writing': boxpct(cam, cuboid(BX0 + 0.12, BX1 - 0.12, 2.98, 2.98, BZ0 + 0.12, BZ1 - 0.1)),
    'hand': {'dx': 0.0, 'dy': -0.42},                                  # where a carried thing hangs, in character heights
    'props': {k: boxpct(cam, v) for k, v in {
        'bag': cuboid(BAGX - 0.2, BAGX + 0.2, BAGY, BAGY, 0, 0.5),
        'duster': cuboid(DUX - 0.13, DUX + 0.13, TY - 0.1, TY - 0.1, TH, TH + 0.09),
        'chalk': cuboid(CHX - 0.05, CHX + 0.2, TY - 0.15, TY - 0.15, TH, TH + 0.12),
    }.items()},
    'seatDrop': 0.3,
    'behindBack': ['board', 'table'],                                 # stands behind the back-row desks (drawn over you there)                                                   # sitting lowers your character by 30 % of its height
}

# ── render the layers ────────────────────────────────────────────────────────
ALL = {'back': back_desks, 'desk': my_desk, 'bag': bag, 'duster': duster, 'chalk': chalk, 'bookc': bookc, 'booko': booko}
props_objs = [o for v in ALL.values() for o in v]

def render(name, show, transparent):
    for o in bpy.data.objects:
        if o.type == 'MESH':
            o.hide_render = o in props_objs and o not in show
            o.is_holdout = False
    if transparent:                                                    # the room + your desk cut out what's in front
        for o in bpy.data.objects:
            if o.type == 'MESH' and o not in show:
                o.hide_render = False if (o not in props_objs or o in my_desk or o in back_desks) else True
                o.is_holdout = True
    scene.render.film_transparent = transparent
    scene.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    scene.render.filepath = os.path.join(OUT_DIR, name + '.webp')
    bpy.ops.render.render(write_still=True)
    print('rendered', name, os.path.getsize(scene.render.filepath) // 1024, 'KB')

os.makedirs(OUT_DIR, exist_ok=True)
render('school', [], False)
render('school_desk', my_desk, True)
render('school_back', back_desks, True)
for k in ('bag', 'duster', 'chalk', 'bookc', 'booko'):
    render('school_' + k, ALL[k], True)
if SCHOOL_JSON:
    os.makedirs(os.path.dirname(SCHOOL_JSON), exist_ok=True)
    json.dump(out, open(SCHOOL_JSON, 'w'), indent=1)
print(json.dumps(out)[:900])
print('done school')
