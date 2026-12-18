# 54ling animated UI icons (12/17, user: "learn application animation ... icons animations first until we perfect it").
# Builds on ui_icons.py (same look: matte, plum ink hull, top-left light, transparent) and renders each animation as
# PNG frames; ffmpeg packs them into an animated WebP with alpha (works in every browser, Safari included).
#   blender -b -P art/blender/ui_icon_anim.py -- <out dir> [size=256] [anim,anim,...]
# Anims: flame_loop (streak flame flicker, seamless loop), star_pop (XP star earned: pop in with a turn, settle).
# Every frame is computed from phase = f / N, so loops close exactly and nothing is random.
import bpy, sys, os, math, importlib.util
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ['UI_ICONS_LIB'] = '1'
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(args[0] if args else 'ui_anim_out')
SIZE = int(args[1]) if len(args) > 1 else 256
ONLY = set(args[2].split(',')) if len(args) > 2 and args[2] != 'all' else None
sys.argv = [sys.argv[0], '--', OUT, str(SIZE)]
spec = importlib.util.spec_from_file_location('ui_icons', os.path.join(HERE, 'ui_icons.py'))
U = importlib.util.module_from_spec(spec)
spec.loader.exec_module(U)


def frame_fixed(sc, name, margin):
    """Camera framed once on the rest pose, with room for the motion (margin > 1)."""
    U.frame(sc, name)
    sc.camera.data.ortho_scale *= margin


def render_frames(sc, name, n, pose):
    d = os.path.join(OUT, name)
    os.makedirs(d, exist_ok=True)
    for f in range(n):
        pose(f / n, f)
        bpy.context.view_layer.update()
        sc.render.filepath = os.path.join(d, f'f{f:03d}.png')
        bpy.ops.render.render(write_still=True)
    print('anim', name, n, 'frames ->', d)


def png(sc):
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGBA'


# ── flame_loop: 24 frames @ 24 fps = 1 s loop ────────────────────────────────────────────────────────────────
def flame_shape(o, base, h, w, sway, phase, lean0=0.35, stretch=0.0):
    """Re-shape the teardrop each frame: the tip sways and the body breathes; the bottom stays put."""
    for v, b in zip(o.data.vertices, base):
        t = (b.z + 1) / 2
        r = math.hypot(b.x, b.y)
        nx, ny = (b.x / r, b.y / r) if r > 1e-5 else (0, 0)
        prof = math.sin(math.pi * t) ** 0.7 * (1 - t) ** 0.55 * 1.5
        breathe = 1 + 0.05 * math.sin(2 * math.pi * (phase * 2) + 1.0) + stretch
        thin = 1 - 0.6 * stretch  # taller = thinner (volume kept)
        sw = sway(t) if callable(sway) else sway * t ** 2.2
        v.co.x = nx * prof * w * thin + lean0 * w * t ** 3 + sw
        v.co.y = ny * prof * w * 0.75 * thin
        v.co.z = t * h * 2.2 * breathe
    o.data.update()


def a_flame_loop(sc):
    outer = U.flame_obj(1.0, 0.85)
    U.finish(outer, U.mat('#ff7a1a', 0.5))
    inner = U.flame_obj(0.62, 0.48)
    inner.location = (0.06, -0.55, 0.04)
    U.finish(inner, U.mat('#ffd23f', 0.5), outline=0)
    # rest shape = unit sphere coords again (flame_obj overwrote them), rebuilt from a fresh sphere
    tmp = U.add('uv_sphere', segments=32, ring_count=24, radius=1)
    base = [v.co.copy() for v in tmp.data.vertices]
    bpy.data.objects.remove(tmp)
    frame_fixed(sc, 'flame', 1.22)

    # embers: two small matte drops that break off the tip, rise, drift and shrink to nothing (seamless: size 0 at both ends)
    embers = []
    for k in range(2):
        e = U.flame_obj(0.17, 0.14)
        U.finish(e, U.mat('#ff9a2e', 0.5), outline=0.03)
        embers.append(e)

    def flick(x):  # skewed wave: snaps one way fast, eases back slow (fire flicks, it doesn't swing)
        return math.sin(x) + 0.32 * math.sin(2 * x + 0.5)

    def pose(p, f):
        s = 2 * math.pi * p
        # travelling wave up the body: higher points lag behind (phase - 2.2 t), so the tip whips after the base
        flame_shape(outer, base, 1.0, 0.85, lambda t: 0.15 * t ** 2 * flick(s - 2.2 * t) + 0.04 * t ** 3 * math.sin(3 * s - 3 * t), p,
                    stretch=0.06 * flick(2 * s + 0.4))
        flame_shape(inner, base, 0.62, 0.48, lambda t: 0.13 * t ** 2 * flick(s + 1.4 - 2.6 * t), (p + 0.25) % 1,
                    lean0=0.2, stretch=0.10 + 0.12 * math.sin(3 * s + 1.1))
        for k, e in enumerate(embers):
            life = (p * 2 + k * 0.5) % 1          # 2 rises per loop each, half a cycle apart
            sz = math.sin(math.pi * life) ** 1.4
            e.scale = (sz, sz, sz)
            e.location = (0.3 + 0.4 * life * (1 if k else -0.7) + 0.05 * math.sin(6 * s), -0.2, 2.0 + 0.5 * life)  # born just ABOVE the tip
    render_frames(sc, 'flame_loop', 24, pose)


# ── star_pop: 15 frames @ 30 fps = 0.5 s, holds on the last frame ───────────────────────────────────────────
def spring(t):
    """0 -> 1 with one overshoot (~12 %) and a settle: under-damped spring, normalised to end exactly at 1."""
    if t <= 0:
        return 0.0
    if t >= 1:
        return 1.0
    return 1 - math.exp(-6.5 * t) * math.cos(9.0 * t) * (1 - t) ** 0.3


def a_star_pop(sc):
    U.i_star()
    star = U.PARTS[0]
    frame_fixed(sc, 'star', 1.6)
    rest_rot = star.rotation_euler.copy()
    rest_loc = star.location.copy()
    view = Vector((0.0, 1.0, -0.42)).normalized()  # the camera's look direction in ui_icons.frame
    # sparks: 6 small matte diamonds, made after framing so they don't move the camera
    sparks = []
    for k in range(4):
        d = U.prism([(0, 0.3), (0.12, 0), (0, -0.3), (-0.12, 0)], 0.1)
        U.finish(d, U.mat('#ffc83d', 0.4, 0.25), smooth=False, outline=0.04)
        sparks.append(d)

    def pose(p, f):
        t = f / 14  # last frame = rest
        k = 0.25 + 0.75 * spring(t)                # size: 25 % -> ~112 % -> 100 %
        vel = (spring(min(1, t + 0.04)) - spring(max(0, t - 0.04))) / 0.08
        st = max(-0.12, min(0.12, 0.05 * vel))     # moving fast = stretched, slowing at the peak = squashed
        star.scale = (k * (1 - st * 0.6), k * (1 - st * 0.6), k * (1 + st))
        rise = 1 - spring(t)                       # arc: comes up from low-left and lands on its spot
        star.location = rest_loc + Vector((-0.25 * rise, 0, -0.55 * rise))
        roll = math.radians(-28) * math.exp(-5 * t) * math.cos(10 * t)  # wobble flat to the screen, settles to 0
        star.rotation_euler = rest_rot.copy()
        star.rotation_euler.rotate(__import__('mathutils').Quaternion(view, roll))
        b = (t - 0.16) / 0.34                      # burst fires WITH the peak (frame ~3-4), gone by frame 7
        for j, d in enumerate(sparks):
            a = math.radians(45 + j * 90)
            on = 0 < b < 1
            r = 0.95 + 0.4 * (1 - (1 - min(max(b, 0), 1)) ** 2)   # ease-out outward
            sz = (math.sin(math.pi * b) ** 0.6 if on else 0)
            d.scale = (sz, sz, sz)
            d.location = rest_loc + Vector((r * math.cos(a), -0.3, r * math.sin(a)))
            d.rotation_euler = (math.pi / 2, a - math.pi / 2, 0)
    render_frames(sc, 'star_pop', 15, pose)


ANIMS = {'flame_loop': a_flame_loop, 'star_pop': a_star_pop}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, build in ANIMS.items():
        if ONLY and name not in ONLY:
            continue
        U.SIZE = SIZE
        sc = U.setup()
        png(sc)
        build(sc)
