# The ingredients label on the back of the 54ling glass carton (12/16): drawn as a picture (plain Python + PIL) for
# logo_carton_anim.py. PLACEHOLDER LINES: the user gives the real text later; keep LINES in step with
# src/components/landing/LogoScroll.tsx (the page shows the same lines as real text when it zooms in).
#   python art/blender/carton_label.py [out.png]
import sys, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'ui_renders', 'carton_label.png')
TITLE = 'INGREDIENTS'
LINES = ['54 countries', '15 languages', 'real home cooking', 'no sign-in, free']
W, H = 700, 1000
im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.rounded_rectangle((8, 8, W - 8, H - 8), 46, fill='#fff7ea', outline='#4a1233', width=14)
f1 = ImageFont.truetype('C:/Windows/Fonts/comicbd.ttf', 92)
f2 = ImageFont.truetype('C:/Windows/Fonts/comicbd.ttf', 64)
d.text((W / 2, 120), TITLE, font=f1, fill='#a80d2c', anchor='mm')
d.line((70, 190, W - 70, 190), fill='#4a1233', width=8)
for i, t in enumerate(LINES):
    y0 = (190 + H) / 2 - (len(LINES) - 1) * 70        # the lines centred under the title rule, however many there are
    d.text((W / 2, y0 + i * 140), t, font=f2, fill='#4a1233', anchor='mm')
im.save(OUT)
print(OUT)
