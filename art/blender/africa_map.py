# Afroslang first view: a Sims-style 3D map of Africa, rendered from Blender.
#
#   blender -b -P africa_map.py -- <geojson> <out_webp> <layout_json> [percent]
#
# One big picture (north up, seen from the south at an angle) with: biomes
# painted from latitude/longitude, country borders, rivers and lakes, mountains,
# trees, dunes, and a little village for each of the 15 Afroslang languages.
# The layout JSON says where each village lands on the picture (0..1).
import bpy, bmesh, math, json, os, sys, random
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index('--') + 1:]
GEO, OUT, LAYOUT = (os.path.abspath(a) for a in argv[:3])
os.makedirs(os.path.dirname(OUT), exist_ok=True); os.makedirs(os.path.dirname(LAYOUT), exist_ok=True)
PERCENT = int(argv[3]) if len(argv) > 3 else 100
random.seed(5)
rng = np.random.default_rng(5)

RES = (4000, 3412)
LON0, LON1, LAT0, LAT1 = -25.0, 60.0, -42.0, 44.0         # texture extent
TEX = 4096

AFRICA = set('AGO BDI BEN BFA BWA CAF CIV CMR COD COG DJI DZA EGY ERI ESH ETH GAB GHA GIN GMB GNB GNQ KEN LBR LBY LSO '
             'MAR MDG MLI MOZ MRT MWI NAM NER NGA RWA SDN SDS SEN SLE ABV SOM SWZ TCD TGO TUN TZA UGA ZAF ZMB ZWE'.split())
NEIGHBOURS = set('ESP PRT ITA GRC TUR CYP -99 SYR LBN ISR PSE JOR IRQ SAU YEM OMN ARE QAT KWT IRN'.split())

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ── Country outlines ─────────────────────────────────────────────────────────
geo = json.load(open(GEO, encoding='utf-8'))
rings_af, rings_nb = [], []
COUNTRY_RINGS = {}          # iso3 -> [ring, ...]
NAMES = {}
for f in geo['features']:
    fid = f.get('id')
    if fid not in AFRICA:
        continue
    NAMES[fid] = f['properties']['name']
    g = f['geometry']
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for poly in polys:
        ring = poly[0]
        if ring[0] == ring[-1]:
            ring = ring[:-1]
        r = [(float(x), float(y)) for x, y in ring]
        rings_af.append(r)
        COUNTRY_RINGS.setdefault(fid, []).append(r)

# Region colours from the user's AfroSlang map reference (phone, 12/07).
REGION_OF = {}
for iso in 'MAR ESH DZA TUN LBY EGY'.split(): REGION_OF[iso] = 'north'
for iso in 'MRT MLI NER SEN GMB GNB GIN SLE LBR CIV BFA GHA TGO BEN NGA'.split(): REGION_OF[iso] = 'west'
for iso in 'TCD CMR CAF GNQ GAB COG COD'.split(): REGION_OF[iso] = 'central'
for iso in 'SDN SDS ERI DJI ETH SOM ABV KEN UGA RWA BDI TZA MDG'.split(): REGION_OF[iso] = 'east'
for iso in 'AGO ZMB MWI MOZ ZWE NAM BWA ZAF LSO SWZ'.split(): REGION_OF[iso] = 'south'
COUNTRY_COL = {
    'MAR': '#e5232b', 'ESH': '#ee4b5f', 'DZA': '#f26a1b', 'TUN': '#f6a523', 'LBY': '#f7c21d', 'EGY': '#f27b1a',
    'MRT': '#86d63c', 'MLI': '#1f8f3a', 'NER': '#5ec93a', 'SEN': '#4dc43b', 'GMB': '#2fa83a', 'GNB': '#7fd83a',
    'GIN': '#3fbf3a', 'SLE': '#36ad3a', 'LBR': '#2a9a38', 'CIV': '#2fa83a', 'BFA': '#2bb04a', 'GHA': '#1f9a3a',
    'TGO': '#7fd83a', 'BEN': '#3fb53a', 'NGA': '#1e8a35',
    'TCD': '#2b7fe0', 'CMR': '#3592ea', 'CAF': '#6eaaf0', 'GNQ': '#80b8f2', 'GAB': '#1f5fd0', 'COG': '#2357c8', 'COD': '#4b91e8',
    'SDN': '#e04fc0', 'SDS': '#9b3fc0', 'ERI': '#bf50c8', 'DJI': '#e0208f', 'ETH': '#c85ad0', 'SOM': '#ec74d2',
    'ABV': '#ec74d2', 'KEN': '#e24fb8', 'UGA': '#a252d8', 'RWA': '#8a3fd0', 'BDI': '#b462d8', 'TZA': '#9a44c8', 'MDG': '#8a3fc0',
    'AGO': '#f5821f', 'ZMB': '#f6c21c', 'MWI': '#f6b41c', 'MOZ': '#b5651d', 'ZWE': '#c88a2a', 'NAM': '#f59a2a',
    'BWA': '#f2a52a', 'ZAF': '#f6a81c', 'LSO': '#b5651d', 'SWZ': '#f6a81c',
}

# ── Painted textures (numpy) ─────────────────────────────────────────────────
lon = np.linspace(LON0, LON1, TEX, dtype=np.float32)
lat = np.linspace(LAT0, LAT1, TEX, dtype=np.float32)
LON, LAT = np.meshgrid(lon, lat)             # row 0 = south (Blender images start at the bottom)

def fill_mask(rings):
    m = np.zeros((TEX, TEX), bool)
    for ring in rings:
        P = np.array(ring, np.float32)
        x0, y0 = P[:, 0], P[:, 1]
        x1, y1 = np.roll(x0, -1), np.roll(y0, -1)
        r0 = int(max(0, (P[:, 1].min() - LAT0) / (LAT1 - LAT0) * TEX - 1))
        r1 = int(min(TEX - 1, (P[:, 1].max() - LAT0) / (LAT1 - LAT0) * TEX + 1))
        for r in range(r0, r1 + 1):
            y = lat[r]
            hit = ((y0 <= y) & (y1 > y)) | ((y1 <= y) & (y0 > y))
            if not hit.any():
                continue
            xs = np.sort(x0[hit] + (y - y0[hit]) * (x1[hit] - x0[hit]) / (y1[hit] - y0[hit]))
            for a, b in zip(xs[0::2], xs[1::2]):
                c0 = int(np.ceil((a - LON0) / (LON1 - LON0) * (TEX - 1)))
                c1 = int(np.floor((b - LON0) / (LON1 - LON0) * (TEX - 1)))
                if c1 >= c0:
                    m[r, c0:c1 + 1] ^= True
    return m

def zoom(small):
    h, w = small.shape
    ys = np.linspace(0, h - 1, TEX); xs = np.linspace(0, w - 1, TEX)
    y0 = np.floor(ys).astype(int); x0 = np.floor(xs).astype(int)
    y1 = np.minimum(y0 + 1, h - 1); x1 = np.minimum(x0 + 1, w - 1)
    fy = (ys - y0)[:, None]; fx = (xs - x0)[None, :]
    a = small[y0][:, x0]; b = small[y0][:, x1]; c = small[y1][:, x0]; d = small[y1][:, x1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy

def fbm(*sizes):
    out = np.zeros((TEX, TEX), np.float32)
    amp = 1.0
    for s in sizes:
        out += amp * zoom(rng.random((s, s)).astype(np.float32))
        amp *= 0.5
    return (out - out.min()) / (out.max() - out.min())

def hexc(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)

def sig(x, at, width):
    return 1 / (1 + np.exp(-(x - at) / width))

print('masks...')
land_af = fill_mask(rings_af)
land = land_af

N1 = fbm(6, 12, 24, 48)
N2 = fbm(20, 40, 80)
col = np.zeros((TEX, TEX, 3), np.float32) + hexc('#f6a81c')
print('countries...')
for iso, rings in COUNTRY_RINGS.items():
    m = fill_mask(rings)
    col[m] = hexc(COUNTRY_COL.get(iso, '#f6a81c'))
col *= (0.95 + 0.08 * N2)[..., None]          # a whisper of texture

def stroke(points, width_deg, c, alpha=1.0, img=None):
    """Paint a polyline (lon, lat) into the texture."""
    img = col if img is None else img
    ppd = TEX / (LON1 - LON0)
    rad = max(1, int(width_deg * ppd / 2))
    c = hexc(c)
    for (ax, ay), (bx, by) in zip(points, points[1:]):
        n = int(max(abs(bx - ax), abs(by - ay)) * ppd * 2) + 1
        for t in np.linspace(0, 1, n):
            x = ax + (bx - ax) * t; y = ay + (by - ay) * t
            cx = int((x - LON0) / (LON1 - LON0) * (TEX - 1)); cy = int((y - LAT0) / (LAT1 - LAT0) * (TEX - 1))
            img[max(0, cy - rad):cy + rad + 1, max(0, cx - rad):cx + rad + 1] = (
                img[max(0, cy - rad):cy + rad + 1, max(0, cx - rad):cx + rad + 1] * (1 - alpha) + c * alpha)

def blob(cx, cy, rx, ry, c, img=None, rot=0.0):
    img = col if img is None else img
    ca, sa = math.cos(rot), math.sin(rot)
    dx, dy = LON - cx, LAT - cy
    u = (dx * ca + dy * sa) / rx; v = (-dx * sa + dy * ca) / ry
    m = (u * u + v * v) <= 1
    img[m] = hexc(c)
    return m

print('borders, rivers, lakes...')
for ring in rings_af:
    stroke(ring + [ring[0]], 0.16, '#fff7fb', alpha=1.0)      # white borders like the reference
WATER = '#4aa8e8'
RIVERS = {
    'Nile': [(31.0, 31.5), (31.2, 30.0), (32.9, 24.0), (32.6, 19.5), (32.5, 15.6), (31.6, 9.5), (31.6, 4.8), (32.4, 2.0), (33.0, 0.4)],
    'BlueNile': [(32.5, 15.6), (34.5, 13.0), (37.3, 12.0)],
    'Niger': [(-10.5, 9.2), (-8.0, 12.6), (-4.5, 14.5), (-3.0, 16.8), (0.0, 16.3), (2.1, 13.5), (4.5, 11.0), (6.7, 7.8), (6.2, 4.5)],
    'Benue': [(6.7, 7.8), (9.0, 8.6), (12.4, 9.3)],
    'Congo': [(12.3, -6.0), (15.3, -4.3), (17.0, -1.5), (18.3, 0.0), (21.5, 1.8), (25.2, 0.5), (26.0, -3.0), (27.0, -5.0), (28.5, -8.0)],
    'Zambezi': [(22.5, -12.0), (23.5, -16.0), (25.8, -17.9), (28.8, -16.5), (31.0, -15.8), (33.6, -16.2), (35.5, -17.8), (36.3, -18.8)],
    'Orange': [(29.0, -29.2), (25.0, -29.8), (21.0, -28.6), (16.5, -28.6)],
    'Senegal': [(-11.0, 13.0), (-12.5, 14.8), (-14.5, 16.4), (-16.5, 16.0)],
    'Limpopo': [(26.5, -24.5), (29.0, -22.3), (32.0, -22.5), (33.5, -25.0)],
}
for pts in RIVERS.values():
    stroke(pts, 0.2, WATER)
lakes = np.zeros((TEX, TEX), bool)
for cx, cy, rx, ry, rot in [(33.0, -1.0, 1.4, 1.5, 0), (29.8, -6.2, 0.35, 2.9, -0.25), (34.6, -12.0, 0.35, 2.6, -0.2),
                            (14.3, 13.2, 0.7, 0.55, 0), (-0.3, 7.6, 0.4, 0.9, 0.3), (37.3, 12.0, 0.35, 0.3, 0),
                            (36.0, 3.6, 0.25, 1.2, 0.1), (30.0, 1.6, 0.25, 0.8, 0.5), (28.0, -16.8, 0.5, 0.2, 0.6)]:
    lakes |= blob(cx, cy, rx, ry, WATER, rot=rot)

# Sea: deep blue with a lighter shelf around the coast.
print('sea...')
shelf = land.copy()
for _ in range(14):
    shelf = shelf | np.roll(shelf, 1, 0) | np.roll(shelf, -1, 0) | np.roll(shelf, 1, 1) | np.roll(shelf, -1, 1)
sea = np.zeros((TEX, TEX, 3), np.float32) + hexc('#f5bfe0')       # pink sea, like the reference
sea = np.where(shelf[..., None], hexc('#fbd9ee'), sea)
sea *= (0.96 + 0.06 * N1)[..., None]

def to_image(name, rgb):
    img = bpy.data.images.new(name, TEX, TEX, alpha=False)
    px = np.ones((TEX, TEX, 4), np.float32)
    px[..., :3] = np.clip(rgb, 0, 1)
    img.pixels.foreach_set(px.ravel())
    img.pack()
    return img

IMG_LAND = to_image('LandTex', col)
IMG_SEA = to_image('SeaTex', sea)
del col, sea

def mapped_mat(name, img, rough=0.95, dark=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1 / (LON1 - LON0), 1 / (LAT1 - LAT0), 1)
    mp.inputs['Location'].default_value = (-LON0 / (LON1 - LON0), -LAT0 / (LAT1 - LAT0), 0)
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img; tx.extension = 'EXTEND'
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], tx.inputs['Vector'])
    if dark < 1:
        mul = nt.nodes.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'
        mul.inputs['Factor'].default_value = 1.0; mul.inputs['B'].default_value = (dark, dark * 0.92, dark * 0.95, 1)
        nt.links.new(tx.outputs['Color'], mul.inputs['A']); nt.links.new(mul.outputs['Result'], b.inputs['Base Color'])
    else:
        nt.links.new(tx.outputs['Color'], b.inputs['Base Color'])
    return m

# ── Simple materials + shape helpers (same family as igbo_village.py) ────────
def lin(h):
    c = hexc(h)
    return [float(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c]

MATS = {}
def mat(name, h, rough=0.9, emit=0.0):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(h), 1)
    b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = (*lin(h), 1); b.inputs['Emission Strength'].default_value = emit
    MATS[name] = m
    return m

COLL = bpy.data.collections.new('Map'); scene.collection.children.link(COLL)
def link(ob, m=None):
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    COLL.objects.link(ob)
    if m is not None:
        ob.data.materials.append(m)
    return ob

def box(loc, size, m, rot=0.0, bv=0.03):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=(0, 0, rot))
    ob = bpy.context.object; ob.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bv:
        md = ob.modifiers.new('Bevel', 'BEVEL'); md.width = bv; md.segments = 2
    return link(ob, m)

def cone(loc, r, h, m, r2=0.0, verts=16, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=h, location=loc, rotation=rot)
    return link(bpy.context.object, m)

def cyl(loc, r, h, m, verts=16):
    return cone(loc, r, h, m, r2=r, verts=verts)

def ball(loc, scale, m, sub=2, lumpy=0.0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=1, location=loc)
    ob = bpy.context.object; ob.scale = scale
    if lumpy:
        tex = bpy.data.textures.new('lump', 'CLOUDS'); tex.noise_scale = 0.5
        d = ob.modifiers.new('Displace', 'DISPLACE'); d.texture = tex; d.strength = lumpy
    return link(ob, m)

def mesh_obj(name, verts, faces, m, solid=0.0):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); scene.collection.objects.link(ob)
    if solid:
        s = ob.modifiers.new('Solid', 'SOLIDIFY'); s.thickness = solid
    return link(ob, m)

# ── Land + sea ───────────────────────────────────────────────────────────────
print('land...')
LAND_H = 0.45
def land_mesh(rings, m_top, m_side, name):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    for ring in rings:
        if len(ring) < 3:
            continue
        vs = [bm.verts.new((x, y, LAND_H)) for x, y in ring]
        try:
            f = bm.faces.new(vs)
        except ValueError:
            continue
        if f.normal.z < 0:
            f.normal_flip()
        ext = bmesh.ops.extrude_face_region(bm, geom=[f])
        down = [e for e in ext['geom'] if isinstance(e, bmesh.types.BMVert)]
        bmesh.ops.translate(bm, verts=down, vec=(0, 0, -LAND_H - 0.3))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.material_index = 0 if f.normal.z > 0.5 else 1
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); scene.collection.objects.link(ob)
    link(ob)
    ob.data.materials.append(m_top); ob.data.materials.append(m_side)
    return ob

M_LAND = mapped_mat('Land', IMG_LAND)
land_mesh(rings_af, M_LAND, mapped_mat('LandSide', IMG_LAND, dark=0.72), 'Africa')
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0))
sea_ob = link(bpy.context.object, mapped_mat('Sea', IMG_SEA, rough=1.0))
sea_ob.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0.0

# Land / water tests for placing things
def on_land(x, y):
    c = int((x - LON0) / (LON1 - LON0) * (TEX - 1)); r = int((y - LAT0) / (LAT1 - LAT0) * (TEX - 1))
    if not (0 <= r < TEX and 0 <= c < TEX):
        return False
    return bool(land_af[r, c]) and not bool(lakes[r, c])

def near_river(x, y, d=0.5):
    for pts in RIVERS.values():
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            ab = Vector((bx - ax, by - ay)); ap = Vector((x - ax, y - ay))
            t = max(0, min(1, ap.dot(ab) / ab.length_squared))
            if (ap - ab * t).length < d:
                return True
    return False

Z = LAND_H   # ground level for everything standing on the land

# ── Mountains ────────────────────────────────────────────────────────────────
M_ROCK = mat('Rock', '#8d6a4a'); M_SNOW = mat('Snow', '#f3efe6'); M_HILL = mat('Hill', '#6f8a46')
def mountain(x, y, r, h, snow=False, m=None):
    ob = cone((x, y, Z + h / 2), r, h, m or M_ROCK, r2=r * 0.08, verts=9)
    tex = bpy.data.textures.new('rock', 'CLOUDS'); tex.noise_scale = 0.4
    d = ob.modifiers.new('Displace', 'DISPLACE'); d.texture = tex; d.strength = 0.25
    sub = ob.modifiers.new('Sub', 'SUBSURF'); sub.levels = 1
    ob.modifiers.move(1, 0)
    if snow:
        cone((x, y, Z + h * 0.86), r * 0.3, h * 0.3, M_SNOW, r2=0.02, verts=9)
mountain(37.35, -3.07, 1.1, 2.2, snow=True)                 # Kilimanjaro
mountain(37.3, -0.15, 0.7, 1.4, snow=True)                  # Mount Kenya
for x, y, r, h in [(-7.9, 31.1, 0.9, 1.5), (-6.0, 31.8, 0.8, 1.2), (-4.0, 32.6, 0.8, 1.1), (-2.0, 33.6, 0.7, 0.9),
                   (0.5, 35.2, 0.6, 0.7), (-9.0, 30.4, 0.7, 1.0)]:
    mountain(x, y, r, h)                                     # Atlas
for x, y, r, h in [(39.5, 11.5, 1.0, 1.1), (38.0, 7.5, 1.0, 1.0), (36.8, 10.6, 0.8, 0.9), (40.5, 8.6, 0.8, 0.8)]:
    mountain(x, y, r, h, m=M_HILL)                           # Ethiopian highlands
for x, y, r, h in [(29.3, -29.3, 0.7, 1.0), (30.0, -28.0, 0.6, 0.8), (28.6, -30.4, 0.6, 0.8)]:
    mountain(x, y, r, h, m=M_HILL)                           # Drakensberg
for x, y, r, h in [(9.2, 4.2, 0.5, 0.9), (17.5, 19.8, 0.9, 0.8), (6.0, 23.3, 1.0, 0.8)]:
    mountain(x, y, r, h)                                     # Cameroon, Tibesti, Hoggar

# ── Trees and dunes as shared-mesh copies (fast) ─────────────────────────────
def join_parts(objs, name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.convert(target='MESH')
    bpy.ops.object.join()
    ob = bpy.context.object; ob.name = name
    return ob

M_LEAF = mat('Leaf', '#4c6b35'); M_LEAF2 = mat('LeafDark', '#335226'); M_TRUNK = mat('Trunk', '#5b3b26')
M_ACACIA = mat('Acacia', '#6b7d36'); M_SAND = mat('Dune', '#e9c27c'); M_BAOBAB = mat('Baobab', '#8a7360')

def base_tree():
    return join_parts([cyl((0, 0, 0.15), 0.05, 0.3, M_TRUNK, verts=6), ball((0, 0, 0.42), (0.22, 0.22, 0.2), M_LEAF2, sub=1, lumpy=0.05),
                       ball((0.08, 0.05, 0.5), (0.15, 0.15, 0.14), M_LEAF, sub=1)], 'BaseTree')
def base_acacia():
    return join_parts([cone((0, 0, 0.22), 0.035, 0.44, M_TRUNK, r2=0.025, verts=6),
                       ball((0, 0, 0.47), (0.32, 0.32, 0.07), M_ACACIA, sub=2)], 'BaseAcacia')
def base_baobab():
    return join_parts([cone((0, 0, 0.25), 0.13, 0.5, M_BAOBAB, r2=0.08, verts=10),
                       *[cone((0.1 * math.cos(a), 0.1 * math.sin(a), 0.55), 0.03, 0.18, M_BAOBAB, r2=0.01, verts=5, rot=(0.6 * math.cos(a), 0.6 * math.sin(a), 0))
                         for a in np.linspace(0, math.tau, 6, endpoint=False)],
                       ball((0, 0, 0.62), (0.2, 0.2, 0.07), M_ACACIA, sub=1)], 'BaseBaobab')
def base_palm():
    parts = [cone((0, 0, 0.25), 0.03, 0.5, M_TRUNK, r2=0.022, verts=6)]
    for a in np.linspace(0, math.tau, 7, endpoint=False):
        d = Vector((math.cos(a), math.sin(a), 0)); s = Vector((-d.y, d.x, 0))
        top = Vector((0, 0, 0.5)); vs = []; fs = []
        for j in range(5):
            u = j / 4; c = top + d * 0.3 * u + Vector((0, 0, 0.08 * u - 0.2 * u * u)); w = 0.06 * math.sin(math.pi * min(1, u * 1.1)) + 0.005
            vs += [tuple(c + s * w), tuple(c - s * w)]
            if j:
                fs.append((2 * j - 2, 2 * j - 1, 2 * j + 1, 2 * j))
        parts.append(mesh_obj('f', vs, fs, M_LEAF, solid=0.01))
    return join_parts(parts, 'BasePalm')
def base_dune():
    ob = ball((0, 0, 0), (0.9, 0.35, 0.16), M_SAND, sub=3)
    return join_parts([ob], 'BaseDune')

BASES = {'tree': base_tree(), 'acacia': base_acacia(), 'baobab': base_baobab(), 'palm': base_palm(), 'dune': base_dune()}
for b in BASES.values():
    b.location = (200, 200, -50)          # originals parked out of sight

VILLAGES = {  # language: (lon, lat)
    'wolof': (-16.2, 14.9), 'moore': (-1.5, 12.4), 'twi': (-1.6, 6.9), 'hausa': (8.5, 12.2), 'yoruba': (3.9, 7.6),
    'igbo': (7.6, 6.0), 'lingala': (17.0, -3.0), 'arabic': (30.6, 29.4), 'berber': (-6.6, 30.0), 'amharic': (38.7, 9.0),
    'somali': (44.6, 4.0), 'swahili': (38.4, -6.6), 'chichewa': (33.4, -13.6), 'shona': (30.6, -19.0), 'zulu': (31.0, -28.4),
}
def clear_of_villages(x, y, d=2.4):
    return all(math.hypot(x - vx, y - vy) > d for vx, vy in VILLAGES.values())

def scatter(kind, n, region, test, scale=(0.8, 1.2)):
    placed = tries = 0
    x0, x1, y0, y1 = region
    while placed < n and tries < n * 40:
        tries += 1
        x, y = random.uniform(x0, x1), random.uniform(y0, y1)
        if not on_land(x, y) or not clear_of_villages(x, y) or near_river(x, y, 0.25) or not test(x, y):
            continue
        ob = bpy.data.objects.new(kind, BASES[kind].data)
        s = random.uniform(*scale)
        ob.location = (x, y, Z); ob.scale = (s, s, s); ob.rotation_euler = (0, 0, random.uniform(0, math.tau))
        COLL.objects.link(ob)
        placed += 1

print('scatter...')
scatter('tree', 70, (8, 31, -6, 6), lambda x, y: True, (1.3, 1.8))                                # Congo basin
scatter('tree', 15, (-14, 8, 4.5, 9), lambda x, y: True, (1.2, 1.6))                               # Guinea forest
scatter('palm', 30, (-17, 10, 4.5, 11), lambda x, y: True)                                         # West African palms
scatter('palm', 40, (29.5, 33.5, 17, 31), lambda x, y: near_river(x, y, 0.8))                      # Nile banks
scatter('acacia', 60, (22, 42, -12, 6), lambda x, y: math.hypot(x - 37.4, y + 3) > 1.4, (0.8, 1.2))  # East African savanna
scatter('acacia', 40, (14, 36, -26, -10), lambda x, y: True, (0.8, 1.2))                          # Southern savanna
scatter('acacia', 25, (-15, 35, 9, 15), lambda x, y: True, (0.7, 1.0))                             # Sahel
scatter('baobab', 18, (-17, 40, -22, 15), lambda x, y: not (-6 < y < 5 and x < 30), (0.9, 1.3))



# ── Villages: a little scene per language ────────────────────────────────────
M = {
    'mud': mat('Mud', '#b8673e'), 'mudDark': mat('MudDark', '#8f4a2b'), 'plaster': mat('Plaster', '#dcb991'),
    'white': mat('White', '#efe8da'), 'ochre': mat('Ochre', '#c98a4a'), 'thatch': mat('Thatch', '#c9a35b'),
    'zinc': mat('Zinc', '#9a9c97', rough=0.6), 'door': mat('Door', '#2a1a12'), 'blue': mat('Blue', '#2c4a6e'),
    'teal': mat('Teal', '#2f7466'), 'red': mat('Red', '#b8322a'), 'gold': mat('Gold', '#e0a426'), 'green': mat('Green', '#3f8f3a'),
    'stone': mat('StoneWall', '#8a8378'), 'sandstone': mat('Sandstone', '#d8b276'), 'wood': mat('Wood', '#7a5235'),
    'swept': mat('Swept', '#e6b277'), 'cream': mat('Cream', '#f2e3c6'), 'black': mat('Black', '#2a1d18'),
    'band': mat('BandRed', '#c3322a'),
}
# ── House types from the user's reference sheet (12/07) ──────────────────────
# A round mud hut + thick thatch cone + bamboo door
# B mud-brick house + clay-tile gable roof, rafter ends, chimney, window
# C flat-roofed adobe + protruding beam ends, arched niches, wooden doors
# D mud shack + corrugated roof held down with rocks, stick lattice
def tex_mat(name, kind, c1, c2, c3=None, scale=1.0):
    """Procedural surface: brick | plank | thatch | bamboo | plaster."""
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.95
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
    add = nt.nodes.new('ShaderNodeMath'); add.operation = 'ADD'
    nt.links.new(sep.outputs['X'], add.inputs[0]); nt.links.new(sep.outputs['Y'], add.inputs[1])
    uv = nt.nodes.new('ShaderNodeCombineXYZ')               # (along the wall, height) -> 2D
    nt.links.new(add.outputs['Value'], uv.inputs['X']); nt.links.new(sep.outputs['Z'], uv.inputs['Y'])
    if kind == 'brick':
        t = nt.nodes.new('ShaderNodeTexBrick'); t.inputs['Scale'].default_value = 9 * scale
        t.inputs['Color1'].default_value = (*lin(c1), 1); t.inputs['Color2'].default_value = (*lin(c2), 1)
        t.inputs['Mortar'].default_value = (*lin(c3 or '#c9a27a'), 1); t.inputs['Mortar Size'].default_value = 0.025
        nt.links.new(uv.outputs['Vector'], t.inputs['Vector']); nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    elif kind in ('plank', 'bamboo'):
        t = nt.nodes.new('ShaderNodeTexWave'); t.bands_direction = 'X'
        t.inputs['Scale'].default_value = (14 if kind == 'plank' else 30) * scale; t.inputs['Distortion'].default_value = 1.5
        r = nt.nodes.new('ShaderNodeValToRGB')
        r.color_ramp.elements[0].color = (*lin(c1), 1); r.color_ramp.elements[1].color = (*lin(c2), 1)
        nt.links.new(uv.outputs['Vector'], t.inputs['Vector']); nt.links.new(t.outputs['Fac'], r.inputs['Fac'])
        nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    elif kind == 'thatch':
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (70 * scale, 70 * scale, 5 * scale)
        t = nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Detail'].default_value = 3
        r = nt.nodes.new('ShaderNodeValToRGB')
        r.color_ramp.elements[0].color = (*lin(c1), 1); r.color_ramp.elements[1].color = (*lin(c2), 1)
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], t.inputs['Vector'])
        nt.links.new(t.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    else:   # plaster
        t = nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 6 * scale; t.inputs['Detail'].default_value = 6
        r = nt.nodes.new('ShaderNodeValToRGB')
        r.color_ramp.elements[0].color = (*lin(c1), 1); r.color_ramp.elements[1].color = (*lin(c2), 1)
        nt.links.new(tc.outputs['Object'], t.inputs['Vector']); nt.links.new(t.outputs['Fac'], r.inputs['Fac'])
        nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    MATS[name] = m
    return m

T = {
    'mudwall': tex_mat('MudWall', 'plaster', '#a8683f', '#c28552'),
    'mudwallDark': tex_mat('MudWallDark', 'plaster', '#7c5234', '#a06d45'),
    'adobe': tex_mat('Adobe', 'plaster', '#c98d55', '#deaa72'),
    'adobeWhite': tex_mat('AdobeWhite', 'plaster', '#e2d9c8', '#f4efe4'),
    'adobeSand': tex_mat('AdobeSand', 'plaster', '#cfa66c', '#e4c48c'),
    'brick': tex_mat('MudBrick', 'brick', '#9c5f3c', '#b47149', '#c9a27a'),
    'tile': tex_mat('ClayTile', 'brick', '#9a4a32', '#b55a3c', '#7d3a28', scale=2.2),
    'plank': tex_mat('Plank', 'plank', '#6e4a2c', '#9a6d43'),
    'bamboo': tex_mat('Bamboo', 'bamboo', '#b99a55', '#d9c07a'),
    'straw': tex_mat('Straw', 'thatch', '#a8884a', '#d6b873'),
}
M_GLASS = mat('Glass', '#3a4650', rough=0.3)
M_RIB = MATS.get('Zinc') or mat('Zinc', '#9a9c97', rough=0.6)

S = 0.95     # building scale (in degrees!)
def disc(x, y, r=1.6):
    cyl((x, y, Z + 0.01), r, 0.02, M['swept'], verts=48)

def hut_a(x, y, s=1.0, tall=False, band=False):
    k = S * s
    cyl((x, y, Z + 0.3 * k), 0.45 * k, 0.6 * k, T['mudwall'], verts=20)
    if band:
        cyl((x, y, Z + 0.14 * k), 0.455 * k, 0.09 * k, M['band'], verts=20)
        cyl((x, y, Z + 0.2 * k), 0.458 * k, 0.03 * k, M['black'], verts=20)
    rh = 0.85 if tall else 0.6
    cone((x, y, Z + (0.56 + rh / 2) * k), 0.64 * k, rh * k, T['straw'], r2=0.05 * k, verts=20)
    cyl((x, y, Z + 0.57 * k), 0.645 * k, 0.07 * k, T['straw'], verts=20)          # thick eave
    cone((x, y, Z + (0.56 + rh + 0.06) * k), 0.07 * k, 0.16 * k, T['straw'], r2=0.0, verts=8)   # top knot
    box((x, y - 0.44 * k, Z + 0.22 * k), (0.26 * k, 0.04 * k, 0.42 * k), T['bamboo'], bv=0)

def house_b(x, y, w=1.1, d=0.8, h=0.6, s=1.0):
    k = S * s; W_, D_, H_ = w * k, d * k, h * k
    box((x, y, Z + H_ / 2), (W_, D_, H_), T['brick'], bv=0.01)
    box((x + W_ * 0.15, y - D_ / 2 - 0.006, Z + H_ * 0.36), (0.22 * k, 0.03 * k, H_ * 0.7), T['plank'], bv=0)
    box((x - W_ * 0.22, y - D_ / 2 - 0.006, Z + H_ * 0.58), (0.24 * k, 0.03 * k, 0.24 * k), T['plank'], bv=0)
    box((x - W_ * 0.22, y - D_ / 2 - 0.02, Z + H_ * 0.58), (0.17 * k, 0.02 * k, 0.17 * k), M_GLASS, bv=0)
    hl, hw, hh, z0 = W_ / 2 + 0.06 * k, D_ / 2 + 0.12 * k, 0.32 * k, Z + H_
    v = [(-hl, -hw, 0), (hl, -hw, 0), (hl, hw, 0), (-hl, hw, 0), (-hl, 0, hh), (hl, 0, hh)]
    mesh_obj('TileRoof', [(x + a, y + b, z0 + c) for a, b, c in v], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)], T['tile'])
    for side in (-1, 1):                                   # rafter ends poking out at the gables
        for t in (0.0, 0.5, 0.9):
            box((x + side * (hl + 0.05 * k), y - hw * (1 - t), z0 + hh * t), (0.14 * k, 0.04 * k, 0.04 * k), T['plank'], bv=0)
    box((x - W_ * 0.3, y + 0.05 * k, z0 + hh * 0.9), (0.12 * k, 0.12 * k, 0.22 * k), T['brick'], bv=0.005)   # chimney

def house_c(x, y, w=1.2, d=0.8, h=0.62, wall='adobe', s=1.0, pinnacles=False, trim=None):
    k = S * s; W_, D_, H_ = w * k, d * k, h * k
    box((x, y, Z + H_ / 2), (W_, D_, H_), T[wall], bv=0.008)
    box((x + W_ * 0.25, y + D_ * 0.1, Z + H_ + 0.07 * k), (W_ * 0.35, D_ * 0.6, 0.14 * k), T[wall], bv=0.008)   # raised roof part
    for i in range(7):                                     # viga beam ends along the front
        cyl_x = x - W_ / 2 + (i + 0.5) * W_ / 7
        ob = cone((cyl_x, y - D_ / 2 - 0.04 * k, Z + H_ * 0.9), 0.022 * k, 0.12 * k, T['plank'], r2=0.022 * k, verts=6,
                  rot=(math.radians(90), 0, 0))
    for dx in (-0.3, 0.3):                                 # two wooden doors
        box((x + dx * W_, y - D_ / 2 - 0.006, Z + H_ * 0.34), (0.2 * k, 0.03 * k, H_ * 0.66), T['plank'], bv=0)
    for dx in (-0.08, 0.08, 0.0):                          # arched niches
        box((x + dx * W_, y - D_ / 2 - 0.004, Z + H_ * 0.68), (0.06 * k, 0.02 * k, 0.1 * k), M['door'], bv=0)
    if trim:
        box((x, y - D_ / 2 - 0.008, Z + H_ * 0.8), (W_ * 0.96, 0.02 * k, 0.04 * k), M[trim], bv=0)
    if pinnacles:
        for dx in (-1, 1):
            for dy in (-1, 1):
                cone((x + dx * W_ / 2 * 0.92, y + dy * D_ / 2 * 0.92, Z + H_ + 0.1 * k), 0.06 * k, 0.22 * k, T[wall], verts=6)

def shack_d(x, y, w=1.2, d=0.75, h=0.55, s=1.0):
    k = S * s; W_, D_, H_ = w * k, d * k, h * k
    box((x, y, Z + H_ / 2), (W_, D_, H_), T['mudwallDark'], bv=0.01)
    box((x + W_ * 0.2, y - D_ / 2 - 0.006, Z + H_ * 0.36), (0.22 * k, 0.03 * k, H_ * 0.7), T['plank'], bv=0)
    box((x - W_ * 0.25, y - D_ / 2 - 0.006, Z + H_ * 0.6), (0.18 * k, 0.03 * k, 0.16 * k), T['plank'], bv=0)
    for i in range(5):                                     # stick lattice on the front wall
        a = Vector((x - W_ * 0.45 + i * 0.07 * k, y - D_ / 2 - 0.012, Z + H_ * 0.15))
        rod_ = cone(tuple((a + Vector((0.04 * k, 0, H_ * 0.3)))), 0.008 * k, H_ * 0.6, T['plank'], r2=0.008 * k, verts=4,
                    rot=(0, math.radians(20 if i % 2 else -20), 0))
    roof = box((x, y, Z + H_ + 0.05 * k), (W_ + 0.2 * k, D_ + 0.25 * k, 0.03 * k), M_RIB, bv=0)
    roof.rotation_euler = (math.radians(-8), 0, 0)
    for i in range(7):                                     # rocks holding the sheets down
        ball((x - W_ / 2 + 0.1 * k + random.uniform(0, W_ - 0.2 * k), y + random.uniform(-D_ / 2, D_ / 2) * 0.8,
              Z + H_ + 0.1 * k), (0.06 * k, 0.05 * k, 0.04 * k), M['stone'], sub=1)

def boat(x, y, length, m_hull, sail=None, rot=0.0):
    ob = ball((x, y, Z - 0.42), (length * S / 2, 0.14 * S, 0.1 * S), m_hull, sub=2)
    ob.rotation_euler = (0, 0, rot)
    if sail:
        mesh_obj('Sail', [(x, y, Z - 0.36), (x + 0.02, y, Z - 0.36 + 0.8 * S), (x + 0.45 * S, y, Z - 0.36)], [(0, 1, 2)], M[sail], solid=0.01)
def palm(x, y, s=1.4):
    ob = bpy.data.objects.new('palm', BASES['palm'].data); ob.location = (x, y, Z); ob.scale = (s, s, s)
    ob.rotation_euler = (0, 0, random.uniform(0, math.tau)); COLL.objects.link(ob)
def tree(kind, x, y, s=1.4):
    ob = bpy.data.objects.new(kind, BASES[kind].data); ob.location = (x, y, Z); ob.scale = (s, s, s); COLL.objects.link(ob)

def v_wolof(x, y):
    disc(x, y); house_c(x - 0.45, y + 0.3, wall='adobeWhite', trim='blue'); house_c(x + 0.6, y + 0.5, 0.9, 0.7, 0.5)
    tree('baobab', x + 0.8, y - 0.45, 1.6)
    for k, c in enumerate(('red', 'gold', 'green')):
        boat(x - 2.1, y - 0.5 + k * 0.4, 1.3, M[c])
def v_moore(x, y):
    disc(x, y)
    for dx, dy in ((-0.55, 0.25), (0.5, 0.45), (0.0, -0.35)):
        hut_a(x + dx, y + dy, 0.9)
    for a in np.linspace(0, math.tau, 26, endpoint=False):
        box((x + 1.25 * math.cos(a), y + 1.15 * math.sin(a), Z + 0.12), (0.28, 0.08, 0.24), T['mudwall'], rot=a + math.pi / 2, bv=0.01)
def v_twi(x, y):
    disc(x, y); house_b(x - 0.4, y + 0.3); hut_a(x + 0.6, y + 0.45, 0.9, band=True)
    palm(x + 0.85, y - 0.45); palm(x - 1.0, y - 0.35, 1.2)
def v_hausa(x, y):
    disc(x, y); house_c(x - 0.4, y + 0.25, pinnacles=True); house_c(x + 0.6, y + 0.5, 0.9, 0.7, 0.55, wall='mudwall', pinnacles=True)
    tree('baobab', x + 0.75, y - 0.5, 1.5)
def v_yoruba(x, y):
    disc(x, y); house_b(x - 0.45, y + 0.3); shack_d(x + 0.6, y + 0.5, 0.9)
    palm(x + 0.9, y - 0.5)
def v_igbo(x, y):
    disc(x, y); hut_a(x - 0.5, y + 0.3, 1.05, band=True); hut_a(x + 0.15, y + 0.6, 0.85, band=True); house_b(x + 0.75, y + 0.15, 0.9, 0.7)
    tree('tree', x - 0.1, y + 1.0, 2.2); palm(x + 1.0, y - 0.55); palm(x - 1.05, y - 0.35, 1.2)
def v_lingala(x, y):
    disc(x, y); shack_d(x - 0.4, y + 0.3); house_b(x + 0.6, y + 0.5, 0.9, 0.7)
    palm(x + 0.9, y - 0.45)
def v_arabic(x, y):
    disc(x, y, 1.8); house_c(x + 0.55, y + 0.5, 1.0, 0.8, 0.75, wall='adobeSand'); house_c(x + 1.0, y - 0.25, 0.8, 0.6, 0.5, wall='adobeWhite')
    for dx, dy, s in ((-0.75, 0.4, 1.0), (-0.15, 0.85, 0.75), (-1.15, -0.35, 0.55)):
        cone((x + dx, y + dy, Z + 0.5 * s), 0.8 * s, 1.0 * s, M['sandstone'], r2=0.0, verts=4, rot=(0, 0, math.radians(45)))
    palm(x + 0.3, y - 0.7)
def v_berber(x, y):
    disc(x, y)
    for dx, dy, h in ((-0.45, 0.3, 1.5), (0.5, 0.45, 1.2)):
        cone((x + dx, y + dy, Z + h * S / 2), 0.45 * S, h * S, T['adobe'], r2=0.32 * S, verts=4, rot=(0, 0, math.radians(45)))
        for q in range(4):
            a = math.radians(45 + 90 * q)
            box((x + dx + 0.28 * S * math.cos(a), y + dy + 0.28 * S * math.sin(a), Z + h * S + 0.05), (0.09 * S, 0.09 * S, 0.13 * S), T['adobe'], bv=0)
    house_c(x + 0.1, y - 0.4, 1.0, 0.6, 0.5)
def v_amharic(x, y):
    disc(x, y)
    for dx, dy, s in ((-0.5, 0.3, 1.0), (0.5, 0.45, 0.9), (0.05, -0.4, 0.8)):
        hut_a(x + dx, y + dy, s, tall=True)
def v_somali(x, y):
    disc(x, y); house_c(x - 0.4, y + 0.3, wall='adobeWhite', trim='blue'); house_c(x + 0.6, y + 0.45, 0.9, 0.7, 0.55, wall='adobeWhite', trim='teal')
    tree('acacia', x + 0.75, y - 0.5, 1.6)
def v_swahili(x, y):
    disc(x, y); house_c(x - 0.45, y + 0.3, 1.1, 0.8, 0.8, wall='adobeWhite', trim='wood'); house_c(x + 0.5, y + 0.55, 0.9, 0.7, 0.55, wall='adobeSand')
    palm(x + 0.8, y - 0.3); boat(x + 2.0, y - 0.55, 1.4, M['wood'], sail='cream')
def v_chichewa(x, y):
    disc(x, y)
    for dx, dy in ((-0.45, 0.3), (0.45, 0.5)):
        hut_a(x + dx, y + dy, 0.9, band=True)
    tree('baobab', x - 0.65, y - 0.5, 1.7)
def v_shona(x, y):
    disc(x, y, 1.8)
    for a in np.linspace(0.3, math.tau - 0.6, 30):
        box((x + 1.2 * math.cos(a), y + 0.95 * math.sin(a), Z + 0.16), (0.28, 0.11, 0.32), M['stone'], rot=a + math.pi / 2, bv=0.01)
    cone((x + 0.35, y + 0.2, Z + 0.45), 0.22, 0.9, M['stone'], r2=0.12, verts=12)
    hut_a(x - 0.35, y + 0.15, 0.85); shack_d(x + 0.1, y - 0.5, 0.8, 0.6, 0.45)
def v_zulu(x, y):
    disc(x, y)
    for dx, dy in ((-0.5, 0.3), (0.45, 0.5), (0.05, -0.3)):
        ball((x + dx, y + dy, Z), (0.4 * S, 0.4 * S, 0.52 * S), T['straw'], sub=3)
        box((x + dx, y + dy - 0.38 * S, Z + 0.1 * S), (0.18 * S, 0.04, 0.2 * S), M['door'], bv=0)
    for a in np.linspace(0, math.tau, 36, endpoint=False):
        cyl((x + 1.3 * math.cos(a), y + 1.2 * math.sin(a), Z + 0.12), 0.03, 0.24, T['plank'], verts=5)

BUILD = {'wolof': v_wolof, 'moore': v_moore, 'twi': v_twi, 'hausa': v_hausa, 'yoruba': v_yoruba, 'igbo': v_igbo,
         'lingala': v_lingala, 'arabic': v_arabic, 'berber': v_berber, 'amharic': v_amharic, 'somali': v_somali,
         'swahili': v_swahili, 'chichewa': v_chichewa, 'shona': v_shona, 'zulu': v_zulu}
print('villages...')
for lang, (x, y) in VILLAGES.items():
    BUILD[lang](x, y)

# ── Camera, light, render ────────────────────────────────────────────────────
cam_data = bpy.data.cameras.new('Cam'); cam_data.type = 'ORTHO'; cam_data.ortho_scale = 78
cam = bpy.data.objects.new('Cam', cam_data); scene.collection.objects.link(cam)
cam.rotation_euler = (math.radians(35), 0, 0)
fwd = cam.rotation_euler.to_matrix() @ Vector((0, 0, -1))
target = Vector((17.0, 1.8, 0))
cam.location = target - fwd * 120
scene.camera = cam
scene.render.resolution_x, scene.render.resolution_y = RES
scene.render.resolution_percentage = PERCENT

sun_d = bpy.data.lights.new('Sun', 'SUN'); sun_d.energy = 4.0; sun_d.angle = math.radians(5); sun_d.color = (1.0, 0.88, 0.72)
sun = bpy.data.objects.new('Sun', sun_d); scene.collection.objects.link(sun)
sun.rotation_euler = Vector((0.45, -0.35, -0.82)).to_track_quat('-Z', 'Y').to_euler()
world = bpy.data.worlds.new('W'); world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (*lin('#fbe3f0'), 1)
world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
scene.world = world

scene.render.engine = 'CYCLES'
scene.cycles.samples = 64
scene.cycles.use_denoising = True
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    scene.cycles.device = 'GPU'
except Exception as e:
    print('GPU skipped', e)
scene.view_settings.view_transform = 'Standard'
scene.render.image_settings.file_format = 'WEBP'
scene.render.image_settings.quality = 84
scene.render.image_settings.color_mode = 'RGB'
scene.render.filepath = OUT
bpy.context.view_layer.update()

layout = {'image': '/world/africa/map.webp', 'width': RES[0], 'height': RES[1], 'villages': {}}
for lang, (x, y) in VILLAGES.items():
    c = world_to_camera_view(scene, cam, Vector((x, y, Z)))
    t = world_to_camera_view(scene, cam, Vector((x, y, Z + 1.0)))
    layout['villages'][lang] = {'x': round(c.x, 4), 'y': round(1 - c.y, 4), 'top': round(1 - t.y, 4)}
def centroid(ring):
    a = cx = cy = 0.0
    for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]):
        k = x0 * y1 - x1 * y0
        a += k; cx += (x0 + x1) * k; cy += (y0 + y1) * k
    return (cx / (3 * a), cy / (3 * a)) if abs(a) > 1e-9 else ring[0]
def ring_area(ring):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]))) / 2
LABEL_FIX = {'NGA': (1.5, 0.3), 'MOZ': (2.0, 0.0), 'SOM': (1.5, 1.5), 'DZA': (0.0, 1.0), 'TZA': (0.0, 0.5), 'MLI': (0, 1.0)}
layout['countries'] = {}
for iso, rings in COUNTRY_RINGS.items():
    big = max(rings, key=ring_area)
    area = ring_area(big)
    cx, cy = centroid(big)
    fx, fy = LABEL_FIX.get(iso, (0, 0))
    c = world_to_camera_view(scene, cam, Vector((cx + fx, cy + fy, Z)))
    layout['countries'][iso] = {'name': NAMES[iso], 'region': REGION_OF.get(iso, 'south'), 'x': round(c.x, 4),
                                'y': round(1 - c.y, 4), 'size': round(area, 1)}
with open(LAYOUT, 'w', encoding='utf-8') as f:
    json.dump(layout, f, indent=1)
print('layout ->', LAYOUT)

print('rendering...')
bpy.ops.render.render(write_still=True)
print('rendered', OUT)
