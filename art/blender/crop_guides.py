# Waist-up guide pictures for the lesson screens, one crop box per region shared by all poses so a
# pose swap never jumps. Small: 240 px wide, WEBP q80 (a few KB each).
#   python art/blender/crop_guides.py public/world/characters
import sys, os
from PIL import Image
D = sys.argv[1]
POSES = ['', '_cheer', '_oops']
for r in ['north', 'west', 'central', 'east', 'south']:
    ims = {p: Image.open(os.path.join(D, f'{r}{p}.webp')).convert('RGBA') for p in POSES}
    a = lambda im: im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    sx0, sy0, sx1, sy1 = a(ims[''])
    cut = sy0 + int((sy1 - sy0) * 0.5)               # waist, from the standing figure
    boxes = [a(im) for im in ims.values()]
    x0 = min(b[0] for b in boxes) - 10; x1 = max(b[2] for b in boxes) + 10; y0 = min(b[1] for b in boxes) - 10
    for p, im in ims.items():
        out = im.crop((x0, y0, x1, cut))
        out = out.resize((240, round(out.height * 240 / out.width)), Image.LANCZOS)
        out.save(os.path.join(D, f'guide_{r}{p}.webp'), quality=80, method=6)
    print(r, out.size, [os.path.getsize(os.path.join(D, f'guide_{r}{p}.webp')) // 1024 for p in POSES], 'KB')
