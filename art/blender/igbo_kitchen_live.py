# Live kitchen (user 12/09: "lets get it to feel more gaming, example create a meal for me, free world movement but not
# GTA free world but Sims similar"). Nne's usekwu from igbo_kitchen.py seen from ABOVE at an angle, Sims live-mode
# style: no roof, side walls cut down, the front wall only a stub with a doorway. The learner walks anywhere on the
# floor (src/features/live/LiveRoom.tsx) and uses things with Igbo actions.
#
# Layers (orthographic camera, so the floor maps to the screen by one affine transform):
#   live.webp                 the room with every static thing, fire OFF
#   live_<occluder>.webp      things you can walk behind (low table, drum, yam basket, rack ...), drawn by depth
#   live_<prop>.webp          movable things (wood, salt, pepper, yam, plate, dish) + states (fire, potyam)
# + src/features/live/art/kitchen_live.json: floor -> screen transform, walk bounds, obstacles, items, layer depths.
#
#   blender -b -P art/blender/igbo_kitchen_live.py -- <out_dir> <percent> <json_path>
import sys, os, math, json

HERE = os.path.dirname(os.path.abspath(__file__))
_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
LIVE_OUT = os.path.abspath(_a[0] if _a else 'live_out')
LIVE_PCT = _a[1] if len(_a) > 1 else '100'
LIVE_JSON = os.path.abspath(_a[2]) if len(_a) > 2 else None
LIVE_ONLY = _a[3].split(',') if len(_a) > 3 else None             # optional: only these layers
sys.argv = ['blender', '--', LIVE_OUT, LIVE_PCT]
src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()
exec(src.split('# ── light + camera')[0])                  # the kitchen + props (same objects, same places)

# ── turn the kitchen into a Sims room ───────────────────────────────────────
for o in list(bpy.data.objects):
    if o.type == 'MESH' and (o.name.startswith(('Roof', 'Post', 'Floor', 'Stem', 'Leaf'))):
        bpy.data.objects.remove(o, do_unlink=True)
RX0, RX1, RY0, RY1 = -3.8, 3.8, -2.5, 3.0                          # inside of the walls
plane((0, 0.25, 0), RX1 - RX0, RY1 - RY0, EARTH, name='RoomFloor')
OUTSIDE = noisy('Yard', '#c49a63', '#b38852', scale=12, detail=3, rough=1.0)
plane((0, 0, -0.01), 30, 30, OUTSIDE, name='Yard')
WALLH = 1.1                                                          # cut-down side walls (Sims cutaway)
box((RX0 - 0.12, 0.25, WALLH / 2), (0.24, RY1 - RY0 + 0.24, WALLH), MUD, bevel=0, name='WallLeft')
box((RX1 + 0.12, 0.25, WALLH / 2), (0.24, RY1 - RY0 + 0.24, WALLH), MUD, bevel=0, name='WallRight')
for (a, b) in ((RX0 - 0.24, -0.6), (0.6, RX1 + 0.24)):            # front wall stub with a doorway in the middle
    box(((a + b) / 2, RY0 - 0.12, 0.15), (b - a, 0.24, 0.3), MUD, bevel=0, name='WallFront')
bpy.data.objects['KitchenWall'].scale.x = (RX1 - RX0 + 0.5) / W

# new things for the needs: a sleeping mat (ute), a drum (igba), a basket of yams (ji)
MATX, MATY = 2.55, -1.35
mt = plane((MATX, MATY, 0.012), 1.9, 0.95, stripes('UteMat', ['#d9b56a', '#b88a45', '#8f5a2e'], scale=26), name='Mat')
box((MATX - 0.7, MATY, 0.06), (0.4, 0.7, 0.1), mat('Pillow', '#e8e2d4', 0.8), bevel=0.04, name='Pillow')
DRX, DRY = -3.05, -1.55
drum = [cyl((DRX, DRY, 0.32), 0.24, 0.64, WOODD, verts=24, name='Drum'),
        cyl((DRX, DRY, 0.645), 0.25, 0.02, mat('DrumSkin', '#e2cfa4', 0.7), name='DrumSkin')]
for k in range(8):
    a = k * math.pi / 4
    drum.append(box((DRX + 0.245 * math.cos(a), DRY + 0.245 * math.sin(a), 0.4), (0.015, 0.015, 0.45), mat('DrumCord', '#3a2a1a', 0.9), bevel=0, name='DrumCord'))
YBX, YBY = 2.75, 0.75
ybasket = [cyl((YBX, YBY, 0.17), 0.3, 0.34, BASK, name='YamBasket')]
YAM = noisy('Yam', '#9a7048', '#835c38', scale=30, detail=5, rough=0.95)
for k in range(3):
    a = k * 2.1
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.09, location=(YBX + 0.1 * math.cos(a), YBY + 0.1 * math.sin(a), 0.36))
    y = bpy.context.object; y.scale = (2.4, 1, 1); y.rotation_euler.z = a; link(y, YAM); ybasket.append(y)
bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.1, location=(YBX, YBY - 0.02, 0.47))
yam = bpy.context.object; yam.scale = (2.6, 1, 1); yam.rotation_euler.z = 0.3; link(yam, YAM); yam = [yam]
# yam pieces in the pot (shown once you put the yam in)
potyam = []
for k in range(5):
    a = k * 1.25
    potyam.append(ball((HX + 0.13 * math.cos(a), HY + 0.13 * math.sin(a), 0.76), (0.06, 0.05, 0.03), mat('YamCut', '#f1e6c8', 0.7), name='PotYam'))
# what is in the pot while a dish cooks (one layer per look, the app shows the dish's current one) + the lid
# (12/09 market run: egusi, jollof, bitterleaf soup; "Kpuchie ite" = cover the pot)
def potfill(base_hex, bits=(), noise=None):
    m = noisy('Fill' + base_hex, base_hex, noise, scale=60, detail=6, rough=0.35) if noise else mat('Fill' + base_hex, base_hex, 0.3)
    o = [cyl((HX, HY, 0.765), 0.255, 0.012, m, name='PotFill')]
    for (hexc, n, size) in bits:
        for k in range(n):
            a = k * 2.4 + n; rr = 0.2 * math.sqrt((k + 0.5) / n)
            o.append(ball((HX + rr * math.cos(a), HY + rr * math.sin(a), 0.772), (size, size * 0.8, size * 0.35), mat('Bit' + hexc, hexc, 0.6), name='PotBit'))
    return o
POTLOOK = {
    'broth': potfill('#a8743e', [('#8a2a2a', 5, 0.035), ('#cfc4ae', 3, 0.03)]),                  # meat + stockfish boiling
    'oil': potfill('#c4421a', [('#8a2a2a', 5, 0.035)]),                                          # palm oil in
    'egusi': potfill('#e2a232', [('#f2e2b0', 14, 0.03), ('#8a2a2a', 4, 0.035)]),                 # egusi lumps
    'green': potfill('#d9962a', [('#f2e2b0', 10, 0.028), ('#2f7a2a', 16, 0.032)]),               # + ugu leaves
    'red': potfill('#c8381c', [('#e0602a', 6, 0.03)]),                                            # tomato-pepper stew
    'jollof': potfill('#de561e', [('#a8561f', 4, 0.04)], noise='#c8461a'),                       # jollof rice
    'cocoyam': potfill('#9a6a3a', [('#efe4d2', 8, 0.04), ('#8a2a2a', 4, 0.035)]),                # ede lumps melting
    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in
}
potlid = [cyl((HX, HY, 0.79), 0.29, 0.03, POT, name='PotLid'), ball((HX, HY, 0.81), (0.27, 0.27, 0.06), POT, name='PotLidDome'),
          cyl((HX, HY, 0.885), 0.04, 0.04, WOODD, name='PotLidKnob')]
# fire: the flames on their own layer (lit when the learner puts the wood in)
fire = [bpy.data.objects['Fire'], bpy.data.objects['FireCore']]

# the front door (12/09 open world: "say walk out in the language, door opens"): two posts in the room picture, the
# leaf as two layers, shut and swung out
DY = RY0 - 0.12
DOORW = mat('DoorPlank', '#6b4428', 0.75)
for sx in (-1, 1):
    box((sx * 0.68, DY, 0.6), (0.14, 0.28, 1.2), WOODD, bevel=0.01, name='DoorPost')
def door_leaf(angle):
    hinge = Vector((-0.6, DY, 0)); ca, sa = math.cos(angle), math.sin(angle)
    at = lambda u, z: (hinge.x + u * ca, hinge.y + u * sa, z)
    parts = [box(at(0.58, 0.55), (1.16, 0.06, 1.05), DOORW, bevel=0.01, name='DoorLeaf', rot=(0, 0, angle))]
    for z in (0.22, 0.55, 0.88):
        parts.append(box(at(0.58, z), (1.1, 0.09, 0.08), WOODD, bevel=0.005, name='DoorBatten', rot=(0, 0, angle)))
    parts.append(ball(at(1.0, 0.55), (0.035, 0.05, 0.035), mat('DoorRing', '#b08a3a', 0.4), name='DoorRing'))
    return parts
doorshut = door_leaf(0.0)
dooropen = door_leaf(math.radians(-100))

# ── light + camera (orthographic, Sims angle) ───────────────────────────────
daylight(2.6, '#bcd6ee', 0.75)
ld = bpy.data.lights.new('Fill', 'AREA'); ld.energy = 400; ld.size = 8; ld.color = (1.0, 0.95, 0.88)
lo = bpy.data.objects.new('Fill', ld); scene.collection.objects.link(lo); lo.location = (0, -3.0, 5.0)
lo.rotation_euler = (Vector((0, 0.5, 0)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
IW, IH = 960, 720
cam = camera((0.0, -6.6, 7.0), (0.0, 0.55, 0.0), 50)
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 8.7
bpy.context.view_layer.update()
setup_render(IW, IH, 64)
scene.render.resolution_percentage = int(LIVE_PCT)

# ── layout data for the app ──────────────────────────────────────────────────
def P(x, y, z=0.0):
    p = pt(cam, (x, y, z)); return [round(p[0], 3), round(p[1], 3)]
o0, ox, oy = P(0, 0), P(1, 0), P(0, 1)
up = P(0, 0, 1)
def bx(x0, x1, y0, y1, z0, z1): return boxpct(cam, cuboid(x0, x1, y0, y1, z0, z1))

out = {
    'w': IW, 'h': IH,
    # screen % = o + x * ex + y * ey (floor, z = 0); a body 1 m tall is `upPct` % of the frame high
    'proj': {'o': o0, 'ex': [ox[0] - o0[0], ox[1] - o0[1]], 'ey': [oy[0] - o0[0], oy[1] - o0[1]]},
    'upPct': round(o0[1] - up[1], 3),
    'bounds': [RX0 + 0.25, RX1 - 0.25, RY0 + 0.2, RY1 - 0.35],
    'door': [0.0, RY0 + 0.25],
    # floor areas you can't walk through: [x0, x1, y0, y1]
    'blocks': [
        [TBX - 0.55, TBX + 0.55, TBY - 0.25, TBY + 0.2],              # low table
        [HX - 0.55, HX + 0.55, HY - 0.5, RY1],                        # hearth + pot
        [FX - 0.22, FX + 0.22, FY - 0.22, FY + 0.22],                 # food stool
        [PX - 0.38, CSX + 0.2, PY - 0.5, RY1],                        # udu + cup stool
        [RX - 0.45, RX + 0.45, RY - 0.25, RY1],                       # plate rack
        [YBX - 0.33, YBX + 0.33, YBY - 0.3, YBY + 0.3],               # yam basket
        [DRX - 0.28, DRX + 0.28, DRY - 0.28, DRY + 0.28],             # drum
    ],
    # things you use: where you stand (floor x, y), the tap box (% of the frame), floor depth of the thing
    'items': {
        'wood': {'at': [WX + 0.1, WY - 0.55], 'box': bx(WX - 0.45, WX + 0.45, WY - 0.25, WY + 0.15, 0, 0.3), 'y': WY},
        'salt': {'at': [SAX, SHY - 0.8], 'box': bx(SAX - 0.25, SAX + 0.25, SHY - 0.15, SHY + 0.15, SHZ - 0.05, SHZ + 0.3), 'y': SHY},
        'pepper': {'at': [PEX, SHY - 0.8], 'box': bx(PEX - 0.25, PEX + 0.25, SHY - 0.15, SHY + 0.15, SHZ - 0.05, SHZ + 0.3), 'y': SHY},
        'cup': {'at': [CSX + 0.5, CSY - 0.6], 'box': bx(PX - 0.35, CSX + 0.2, PY - 0.45, PY + 0.3, 0, 0.8), 'y': CSY},
        'plate': {'at': [RX - 0.6, RY - 0.65], 'box': bx(RX - 0.42, RX + 0.42, RY - 0.25, RY + 0.25, 0, 0.62), 'y': RY},
        'pot': {'at': [HX - 0.3, HY - 0.85], 'box': bx(HX - 0.4, HX + 0.4, HY - 0.35, HY + 0.3, 0.3, 0.9), 'y': HY},
        'fire': {'at': [HX - 0.55, HY - 0.7], 'box': bx(HX - 0.5, HX + 0.5, HY - 0.5, HY - 0.15, 0, 0.3), 'y': HY - 0.3},
        'food': {'at': [FX, FY - 0.55], 'box': bx(FX - 0.28, FX + 0.28, FY - 0.25, FY + 0.25, 0, 0.5), 'y': FY},
        'stool': {'at': [SX, SY + 0.02], 'box': bx(SX - 0.3, SX + 0.3, SY - 0.1, SY + 0.3, 0, 0.42), 'y': SY},
        'table': {'at': [TBX + 0.15, TBY + 0.5], 'box': bx(TBX - 0.5, TBX + 0.5, TBY - 0.2, TBY + 0.2, 0, TBH + 0.35), 'y': TBY},
        'yam': {'at': [YBX - 0.6, YBY - 0.2], 'box': bx(YBX - 0.33, YBX + 0.33, YBY - 0.3, YBY + 0.3, 0, 0.6), 'y': YBY},
        'drum': {'at': [DRX + 0.55, DRY + 0.1], 'box': bx(DRX - 0.28, DRX + 0.28, DRY - 0.28, DRY + 0.28, 0, 0.7), 'y': DRY},
        'door': {'at': [0.0, RY0 + 0.3], 'box': bx(-0.6, 0.6, RY0 - 0.35, RY0 + 0.1, 0, 0.9), 'y': RY0},
        'mat': {'at': [MATX - 0.55, MATY], 'box': bx(MATX - 0.95, MATX + 0.95, MATY - 0.48, MATY + 0.48, 0, 0.15), 'y': MATY},
    },
    'seat': [SX, SY + 0.02],                                            # sitting on your stool
    'sleep': [MATX - 0.1, MATY],                                        # lying on the mat
    'doorY': DY - 0.14,                                                  # the door leaf's depth
    'npc': [1.85, 1.55],                                                # Nne, right of the hearth
    'npcSeat': [TBX - 0.65, TBY + 0.5],                                 # where Nne sits to eat (left end of the table)
    # where props land when put down (% of the frame, bottom centre) + their floor depth
    'drops': {'pot': P(HX, HY - 0.05, 0.72) + [HY], 'fire': P(HX - 0.05, HY - 0.4, 0) + [HY - 0.4],
              'table': P(TBX - 0.2, TBY + 0.02, TBH + 0.03) + [TBY]},
    # movable things: home box (% of the frame) + floor depth
    'props': {k: {'box': boxpct(cam, v[0]), 'y': v[1]} for k, v in {
        'wood': (cuboid(WX - 0.42, WX + 0.42, WY, WY, 0, 0.22), WY),
        'salt': (cuboid(SAX - 0.14, SAX + 0.14, SHY, SHY, SHZ + 0.02, SHZ + 0.19), SHY),
        'pepper': (cuboid(PEX - 0.14, PEX + 0.14, SHY, SHY, SHZ + 0.02, SHZ + 0.19), SHY),
        'plate': (cuboid(RX - 0.2, RX + 0.2, RY, RY, 0.43, 0.56), RY),
        'dish': (cuboid(FX - 0.22, FX + 0.22, FY, FY, 0.34, 0.5), FY),
        'yam': (cuboid(YBX - 0.26, YBX + 0.26, YBY, YBY, 0.37, 0.57), YBY),
    }.items()},
    'occluders': {'table': TBY - 0.2, 'drum': DRY - 0.25, 'ybasket': YBY - 0.3, 'stool': SY - 0.2, 'foodstool': FY - 0.2,
                  'hearth': HY - 0.45, 'udu': PY - 0.3, 'rack': RY - 0.2},
}

# ── render the layers ────────────────────────────────────────────────────────
STATIC = {
    'table': table, 'drum': drum, 'ybasket': ybasket,
    'stool': [bpy.data.objects[n] for n in ('MyStool', 'MyStoolTop')],
    'foodstool': [bpy.data.objects['FoodStool']],
    'hearth': [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith(('HearthStone', 'FireStick', 'PotRim', 'Soup', 'Spoon', 'Sphere'))
               and (o.location - Vector((HX, HY, 0.4))).length < 0.9],
    'udu': [o for o in bpy.data.objects if o.type == 'MESH' and (o.name.startswith(('UduNeck', 'CupStool')) or
            (o.location - Vector((PX, PY, 0.34))).length < 0.05)],
    'rack': [o for o in bpy.data.objects if o.name.startswith(('RackTop', 'RackLeg'))],
}
MOVE = {'wood': wood, 'salt': salt, 'pepper': pepper, 'plate': plate, 'dish': food, 'yam': yam, 'fire': fire, 'potyam': potyam, 'cup': cup,
        'potlid': potlid, 'doorshut': doorshut, 'dooropen': dooropen, **{'pot_' + k: v for k, v in POTLOOK.items()}}
HIDDEN_IN_BASE = set(o for k in ('wood', 'salt', 'pepper', 'plate', 'dish', 'yam', 'fire', 'potyam', 'potlid', 'doorshut', 'dooropen', *['pot_' + k for k in POTLOOK]) for o in MOVE[k])
glow = None

def render(name, show, transparent):
    for o in bpy.data.objects:
        if o.type != 'MESH':
            continue
        o.is_holdout = False
        o.hide_render = o in HIDDEN_IN_BASE and o not in show
        if transparent and o not in show:
            o.is_holdout = True
            if o in HIDDEN_IN_BASE:
                o.hide_render = True
            if o.name in ('Yard', 'RoomFloor'):
                o.hide_render = True                                   # the floor never covers anything
    scene.render.film_transparent = transparent
    scene.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    scene.render.filepath = os.path.join(LIVE_OUT, name + '.webp')
    bpy.ops.render.render(write_still=True)
    print('rendered', name, os.path.getsize(scene.render.filepath) // 1024, 'KB')

for l in bpy.data.objects:                                             # the kitchen's fire glow light: off in every layer
    if l.type == 'LIGHT' and l.name.startswith('FireGlow'):
        l.data.energy = 0
os.makedirs(LIVE_OUT, exist_ok=True)
only = LIVE_ONLY
if not only or 'live' in only:
    render('live', [], False)
for k, objs in {**STATIC, **MOVE}.items():
    if not only or k in only:
        render('live_' + k, objs, True)
if LIVE_JSON:
    os.makedirs(os.path.dirname(LIVE_JSON), exist_ok=True)
    json.dump(out, open(LIVE_JSON, 'w'), indent=1)
print(json.dumps(out)[:400])
print('done live kitchen')
