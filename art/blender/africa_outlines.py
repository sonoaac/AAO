# Country outlines for the landing map (run AFTER africa_map.py; plain Python, no Blender):
#
#   python art/blender/africa_outlines.py public/world.geojson src/features/world/art/africa.json
#
# The map is an orthographic render of a flat slab, so (lon, lat) on the land top maps to
# picture coordinates by one affine transform. It is fitted from the villages (their lon/lat
# are the VILLAGES table in africa_map.py, their picture spots are in africa.json), then every
# African country outline is projected, simplified and written into africa.json:
#   countries[iso].path  SVG path in a 0..1000 x 0..1000 box (x = share of width, y = share of height)
#   countries[iso].box   [x0, y0, x1, y1] as shares of the picture
import ast, json, os, re, sys

GEO, LAYOUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'africa_map.py'), encoding='utf-8').read()
VILLAGES = ast.literal_eval(re.sub(r'#[^\n]*', '', re.search(r'VILLAGES = (\{.*?\})', src, re.S).group(1)))
_af = re.search(r"AFRICA = set\('([^']*)'\s*\n\s*'([^']*)'", src)
AFRICA = set(_af.group(1).split() + _af.group(2).split())

layout = json.load(open(LAYOUT, encoding='utf-8'))

# ── Fit x = a*lon + b*lat + c (same for y) by least squares ───────────────────
def solve3(rows, vals):
    # normal equations for 3 unknowns
    A = [[sum(r[i] * r[j] for r in rows) for j in range(3)] for i in range(3)]
    B = [sum(r[i] * v for r, v in zip(rows, vals)) for i in range(3)]
    # Cramer's rule
    def det(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    d = det(A)
    out = []
    for k in range(3):
        m = [row[:] for row in A]
        for i in range(3):
            m[i][k] = B[i]
        out.append(det(m) / d)
    return out

rows, xs, ys = [], [], []
for lang, (lon, lat) in VILLAGES.items():
    v = layout['villages'][lang]
    rows.append((lon, lat, 1.0)); xs.append(v['x']); ys.append(v['y'])
ax = solve3(rows, xs); ay = solve3(rows, ys)
err = max(abs(ax[0] * r[0] + ax[1] * r[1] + ax[2] - x) + abs(ay[0] * r[0] + ay[1] * r[1] + ay[2] - y)
          for r, x, y in zip(rows, xs, ys))
print('affine fit, worst error (share of picture):', round(err, 6))
proj = lambda lon, lat: (ax[0] * lon + ax[1] * lat + ax[2], ay[0] * lon + ay[1] * lat + ay[2])

# ── Douglas-Peucker in picture shares ─────────────────────────────────────────
def simplify(pts, tol):
    if len(pts) < 4:
        return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        (x0, y0), (x1, y1) = pts[i], pts[j]
        dx, dy = x1 - x0, y1 - y0; L = (dx * dx + dy * dy) ** 0.5 or 1e-12
        best, bi = -1, -1
        for k in range(i + 1, j):
            x, y = pts[k]
            d = abs(dy * (x - x0) - dx * (y - y0)) / L
            if d > best:
                best, bi = d, k
        if best > tol:
            keep[bi] = True; stack += [(i, bi), (bi, j)]
    return [p for p, k in zip(pts, keep) if k]

geo = json.load(open(GEO, encoding='utf-8'))
countries = layout.setdefault('countries', {})
for f in geo['features']:
    iso = f.get('id')
    if iso not in AFRICA:
        continue
    g = f['geometry']
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    parts, box = [], [1, 1, 0, 0]
    for poly in polys:
        ring = [proj(lon, lat) for lon, lat in poly[0]]
        if len(ring) > 1 and ring[0] == ring[-1]:
            ring = ring[:-1]          # open the ring: a closed one has zero-length ends and collapses
        ring = simplify(ring, 0.0007)
        if len(ring) < 3:
            continue
        for x, y in ring:
            box = [min(box[0], x), min(box[1], y), max(box[2], x), max(box[3], y)]
        parts.append('M' + 'L'.join(f'{x * 1000:.1f},{y * 1000:.1f}' for x, y in ring) + 'Z')
    c = countries.setdefault(iso, {'name': f['properties']['name']})
    c['path'] = ''.join(parts)
    c['box'] = [round(b, 4) for b in box]

json.dump(layout, open(LAYOUT, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('countries with outlines:', sum(1 for c in countries.values() if 'path' in c),
      ' file KB:', round(os.path.getsize(LAYOUT) / 1024))
